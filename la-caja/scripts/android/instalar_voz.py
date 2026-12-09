"""Instala la actualización local de voz desde una carpeta enviada por ADB.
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
CONSOLE_ANTERIOR = "11a1ab93dac0aa718270c070cb74e349e69cdfde"
ARCHIVOS = {
    "consola.py": "core/assistant/consola.py",
    "voz.py": "core/voice/voz.py",
    "test_voz.py": "tests/test_voz.py",
}


def blob_sha(contenido):
    datos = contenido.decode("utf-8-sig").replace("\r\n", "\n").encode("utf-8")
    return hashlib.sha1(b"blob " + str(len(datos)).encode() + b"\0" + datos).hexdigest()


def main():
    settings = BASE / "config/settings.json"
    if not settings.is_file():
        raise RuntimeError("No se encontró la instalación habitual de LA CAJA.")
    if not (shutil.which("espeak-ng") or shutil.which("espeak")) or not shutil.which("mpv"):
        raise RuntimeError("Faltan paquetes de voz. Ejecutá: pkg install espeak mpv")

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
    voz = config.setdefault("voz", {})
    voz.setdefault("habilitada", False)
    voz.setdefault("idioma", "es")
    voz.setdefault("velocidad", 160)
    nuevos[settings] = (json.dumps(config, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

    marca = datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    respaldo = BASE / "logs" / ("antes-voz-" + marca)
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
             "-s", str(BASE / "tests"), "-p", "test_voz.py"],
            cwd=BASE, check=True)
    except BaseException:
        for destino, contenido in anteriores.items():
            if contenido is None:
                destino.unlink(missing_ok=True)
            else:
                destino.write_bytes(contenido)
        raise
    print("\nVOZ INSTALADA. Copia anterior:", respaldo)
    print("Abrí LA CAJA y usá /voz si o /voz no.")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("No se instaló la actualización:", error)
        sys.exit(1)
