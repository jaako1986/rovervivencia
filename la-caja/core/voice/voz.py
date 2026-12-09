"""Síntesis y reproducción locales; nunca usa shell ni servicios de red."""
import pathlib
import re
import shutil
import subprocess
import tempfile


def texto_para_voz(texto, fuentes=None, cortado=False):
    texto = re.sub(r"\[F\d+\]", "", texto)
    texto = re.sub(r"[*#\x60]", "", texto)
    texto = re.sub(r"[ \t]+", " ", texto).strip()
    if not texto:
        return ""
    if fuentes is None:
        prefijo = "Conocimiento general del modelo, sin respaldo documental. "
        final = ""
    else:
        prefijo = "Respuesta basada en documentos. "
        final = " Fuentes citadas: " + "; ".join(fuentes) + "."
    aviso = " Atención: la respuesta quedó incompleta por el límite de longitud." if cortado else ""
    return prefijo + texto + final + aviso


class VozLocal:
    def __init__(self, config=None):
        config = config or {}
        self.habilitada = bool(config.get("habilitada", False))
        self.idioma = config.get("idioma", "es")
        self.velocidad = int(config.get("velocidad", 160))
        if not isinstance(self.idioma, str) or not re.fullmatch(r"[A-Za-z0-9_+-]{1,32}", self.idioma):
            raise ValueError("Idioma de voz inválido")
        if not 80 <= self.velocidad <= 240:
            raise ValueError("La velocidad de voz debe estar entre 80 y 240")
        self.motor = None
        self.reproductor = None

    def comprobar(self):
        self.motor = shutil.which("espeak-ng") or shutil.which("espeak")
        self.reproductor = shutil.which("mpv")
        if not self.motor or not self.reproductor:
            raise RuntimeError("Falta eSpeak o mpv. Instalalos con: pkg install espeak mpv")

    def activar(self):
        self.comprobar()
        self.habilitada = True

    def desactivar(self):
        self.habilitada = False

    def hablar(self, texto, fuentes=None, cortado=False):
        if not self.habilitada:
            return
        lectura = texto_para_voz(texto, fuentes, cortado)
        if not lectura:
            return
        if not self.motor or not self.reproductor:
            self.comprobar()
        with tempfile.TemporaryDirectory(prefix="la-caja-voz-") as temporal:
            wav = pathlib.Path(temporal) / "respuesta.wav"
            subprocess.run(
                [self.motor, "-v", self.idioma, "-s", str(self.velocidad),
                 "-w", str(wav), "--stdin"],
                input=lectura, text=True, encoding="utf-8",
                stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                check=True, timeout=30)
            subprocess.run(
                [self.reproductor, "--no-config", "--no-video",
                 "--ao=aaudio", "--really-quiet", "--", str(wav)],
                stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                check=True, timeout=180)
