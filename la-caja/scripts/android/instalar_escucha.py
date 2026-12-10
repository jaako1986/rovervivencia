"""Instala preguntas habladas desde una carpeta enviada por ADB.
No descarga archivos, no instala APKs y no modifica modelos ni documentos.
"""
import ast
import datetime
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys

ORIGEN = pathlib.Path(__file__).resolve().parent
BASE = pathlib.Path.home() / "la-caja"
CONSOLE_ANTERIOR = "842da5b38adcfb5277d99ca7bfd97b5602574a66"
ARCHIVOS = {
    "consola.py": "core/assistant/consola.py",
    "escucha.py": "core/voice/escucha.py",
    "test_escucha.py": "tests/test_escucha.py",
}


def blob_sha(contenido):
    datos = contenido.decode("utf-8-sig").replace("\r\n", "\n").encode("utf-8")
    return hashlib.sha1(b"blob " + str(len(datos)).encode() + b"\0" + datos).hexdigest()


def main():
    settings = BASE / "config/settings.json"
    if not settings.is_file():
        raise RuntimeError("No se encontró la instalación habitual de LA CAJA.")
    if not (BASE / "core/voice/voz.py").is_file():
        raise RuntimeError("Instalá primero la salida de voz ya probada.")
    if not shutil.which("termux-microphone-record") or not shutil.which("ffmpeg"):
        raise RuntimeError("Faltan termux-api o ffmpeg.")
    configuracion_actual = json.loads(settings.read_text(encoding="utf-8-sig"))
    reconocimiento_actual = configuracion_actual.get("reconocimiento", {})
    for clave, predeterminado in (
            ("motor", "core/voice/whisper.cpp/build/bin/whisper-cli"),
            ("modelo", "models/ggml-base.bin")):
        if not (BASE / reconocimiento_actual.get(clave, predeterminado)).is_file():
            raise RuntimeError("Falta el reconocedor o modelo Whisper que compilamos.")

    nuevos = {}
    for nombre, relativo in ARCHIVOS.items():
        datos = (ORIGEN / nombre).read_bytes()
        ast.parse(datos.decode("utf-8-sig"), filename=nombre)
        nuevos[BASE / relativo] = datos

    consola = BASE / ARCHIVOS["consola.py"]
    actual = consola.read_bytes()
    if actual != nuevos[consola] and blob_sha(actual) != CONSOLE_ANTERIOR:
        raise RuntimeError("La consola tiene otros cambios locales. No se modificó nada.")

    config = json.loads(settings.read_text(encoding="utf-8-sig"))
    reconocimiento = config.setdefault("reconocimiento", {})
    for clave, valor in {
            "motor": "core/voice/whisper.cpp/build/bin/whisper-cli",
            "modelo": "models/ggml-base.bin",
            "segundos": 8, "hilos": 4, "timeout": 120,
            "version": "v1.9.6",
            "modelo_sha1": "465707469ff3a37a2b9b8d8f89f2f99de7299dac"
    }.items():
        reconocimiento.setdefault(clave, valor)
    nuevos[settings] = (json.dumps(config, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

    marca = datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    respaldo = BASE / "logs" / ("antes-escucha-" + marca)
    anteriores = {}
    for destino in nuevos:
        if destino.is_symlink():
            raise RuntimeError("Se encontró un enlace en un archivo a actualizar; no se modificó nada.")
        anteriores[destino] = destino.read_bytes() if destino.exists() else None
    for destino, contenido in anteriores.items():
        if contenido is not None:
            copia = respaldo / destino.relative_to(BASE)
            copia.parent.mkdir(parents=True, exist_ok=True)
            copia.write_bytes(contenido)

    try:
        for destino, contenido in nuevos.items():
            destino.parent.mkdir(parents=True, exist_ok=True)
            temporal = destino.with_name(destino.name + ".actualizacion")
            temporal.write_bytes(contenido)
            temporal.replace(destino)
        subprocess.run(
            [sys.executable, "-m", "unittest", "discover",
             "-s", str(BASE / "tests"), "-p", "test_escucha.py"],
            cwd=BASE, check=True)
    except BaseException:
        for destino, contenido in anteriores.items():
            if contenido is None:
                destino.unlink(missing_ok=True)
            else:
                destino.write_bytes(contenido)
        raise
    print("\nPREGUNTAS HABLADAS INSTALADAS. Copia anterior:", respaldo)
    print("Abrí LA CAJA, activá /voz si y usá /preguntar.")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("No se instaló la actualización:", error)
        sys.exit(1)
