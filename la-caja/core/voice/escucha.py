"""Grabación explícita y transcripción local. Sin shell, red ni escucha permanente."""
import json
import pathlib
import re
import shutil
import subprocess
import tempfile
import time


class EscuchaLocal:
    def __init__(self, base, config=None):
        config = config or {}
        self.base = pathlib.Path(base)
        self.motor = self.base / config.get(
            "motor", "core/voice/whisper.cpp/build/bin/whisper-cli")
        self.modelo = self.base / config.get("modelo", "models/ggml-base.bin")
        self.segundos = int(config.get("segundos", 8))
        self.hilos = int(config.get("hilos", 4))
        self.timeout = int(config.get("timeout", 120))
        if not 3 <= self.segundos <= 15:
            raise ValueError("La grabación debe durar entre 3 y 15 segundos.")
        if not 1 <= self.hilos <= 8 or not 15 <= self.timeout <= 300:
            raise ValueError("Configuración de reconocimiento inválida.")

    def comprobar(self):
        if not shutil.which("termux-microphone-record"):
            raise RuntimeError("Falta termux-api: pkg install termux-api")
        if not shutil.which("ffmpeg"):
            raise RuntimeError("Falta ffmpeg: pkg install ffmpeg")
        if not self.motor.is_file() or not self.modelo.is_file():
            raise RuntimeError("No se encontró whisper-cli o el modelo Whisper base.")

    def _api(self, *argumentos):
        return subprocess.run(
            ["termux-microphone-record", *argumentos],
            stdin=subprocess.DEVNULL, capture_output=True, text=True,
            encoding="utf-8", check=True, timeout=20).stdout

    def _estado(self):
        try:
            datos = json.loads(self._api("-i"))
        except (ValueError, subprocess.SubprocessError) as error:
            raise RuntimeError(
                "No se pudo consultar el micrófono. Revisá Termux:API y su permiso de micrófono."
            ) from error
        if not isinstance(datos, dict) or not isinstance(datos.get("isRecording"), bool):
            raise RuntimeError("Termux:API devolvió un estado de grabación desconocido.")
        return datos

    def _detener_si_propio(self, audio):
        try:
            estado = self._estado()
            if estado["isRecording"] and estado.get("outputFile") == str(audio):
                self._api("-q")
        except Exception:
            # El límite de Android sigue siendo obligatorio aunque falle la consulta.
            pass

    def transcribir(self, entrada):
        entrada = pathlib.Path(entrada)
        if not entrada.is_file() or entrada.stat().st_size == 0:
            raise RuntimeError("La grabación no se creó o quedó vacía.")
        with tempfile.TemporaryDirectory(prefix="la-caja-transcripcion-") as temporal:
            temporal = pathlib.Path(temporal)
            wav = temporal / "pregunta.wav"
            salida = temporal / "resultado"
            subprocess.run(
                ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error",
                 "-i", str(entrada), "-ar", "16000", "-ac", "1",
                 "-c:a", "pcm_s16le", str(wav)],
                stdin=subprocess.DEVNULL, capture_output=True, text=True,
                check=True, timeout=30)
            subprocess.run(
                [str(self.motor), "-m", str(self.modelo), "-f", str(wav),
                 "-l", "es", "-t", str(self.hilos), "-otxt", "-of", str(salida)],
                stdin=subprocess.DEVNULL, capture_output=True, text=True,
                encoding="utf-8", check=True, timeout=self.timeout)
            texto = " ".join(salida.with_suffix(".txt").read_text(encoding="utf-8").split())
            # Rechazar eventos sin habla; no es un detector de silencio completo.
            if re.fullmatch(r"\s*(?:\[.*\]|\(.*\))\s*", texto):
                return ""
            return texto

    def grabar_y_transcribir(self):
        self.comprobar()
        if self._estado()["isRecording"]:
            raise RuntimeError("Ya hay una grabación activa. No se inició otra.")
        with tempfile.TemporaryDirectory(prefix="la-caja-microfono-") as temporal:
            audio = pathlib.Path(temporal) / "pregunta.m4a"
            iniciada = False
            try:
                mensaje = self._api(
                    "-f", str(audio), "-l", str(self.segundos),
                    "-e", "aac", "-r", "16000", "-c", "1")
                if "Recording started:" not in mensaje:
                    raise RuntimeError(
                        "No se inició la grabación. Revisá el permiso de micrófono. "
                        + mensaje.strip()[:300])
                iniciada = True
                print(
                    "GRABANDO: hablá ahora. Tenés " + str(self.segundos) + " segundos.",
                    flush=True)
                time.sleep(self.segundos + 0.5)
                estado = self._estado()
                if estado["isRecording"]:
                    if estado.get("outputFile") != str(audio):
                        raise RuntimeError("La grabación activa pertenece a otra solicitud.")
                    self._api("-q")
                    limite = time.monotonic() + 3
                    while self._estado()["isRecording"]:
                        if time.monotonic() >= limite:
                            raise RuntimeError("No se pudo confirmar el cierre del micrófono.")
                        time.sleep(0.25)
                if not audio.is_file() or audio.stat().st_size == 0:
                    raise RuntimeError("Android no creó una grabación utilizable.")
                print("Transcribiendo en el teléfono...", flush=True)
                return self.transcribir(audio)
            finally:
                if iniciada:
                    self._detener_si_propio(audio)
