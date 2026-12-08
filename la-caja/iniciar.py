import json
import pathlib
import subprocess
import sys
import time
import urllib.request

BASE = pathlib.Path(__file__).resolve().parent
CONFIG = BASE / "config/settings.json"
PREDETERMINADA = {
    "servidor": "core/llm/llama.cpp/build/bin/llama-server",
    "modelo": "models/Qwen3-1.7B-Q4_K_M.gguf",
    "indexador": "core/knowledge/indexar.py",
    "asistente": "core/assistant/consola.py",
    "registro": "logs/servidor.txt",
    "contexto": 2048,
    "hilos": 4,
    "espera_segundos": 120
}
CONFIG.parent.mkdir(parents=True, exist_ok=True)
if not CONFIG.exists():
    CONFIG.write_text(json.dumps(PREDETERMINADA, indent=2))
config = json.loads(CONFIG.read_text())

def disponible():
    try:
        with urllib.request.urlopen(
                "http://127.0.0.1:8080/health", timeout=2) as respuesta:
            return json.load(respuesta).get("status") == "ok"
    except Exception:
        return False

def main():
    for nombre in ("servidor", "modelo", "indexador", "asistente"):
        if not (BASE / config[nombre]).is_file():
            raise RuntimeError("Falta el archivo: " + config[nombre])

    print("Actualizando biblioteca...", flush=True)
    subprocess.run(
        [sys.executable, str(BASE / config["indexador"]), "indexar"],
        check=True)

    proceso = None
    try:
        if disponible():
            print("El modelo ya está cargado.", flush=True)
        else:
            print("Cargando el modelo...", flush=True)
            registro = BASE / config["registro"]
            registro.parent.mkdir(parents=True, exist_ok=True)
            comando = [
                str(BASE / config["servidor"]),
                "-m", str(BASE / config["modelo"]),
                "-c", str(config["contexto"]),
                "-t", str(config["hilos"]),
                "--parallel", "1",
                "--host", "127.0.0.1",
                "--port", "8080",
                "--reasoning", "off"]
            with registro.open("a") as salida:
                proceso = subprocess.Popen(
                    comando, stdout=salida,
                    stderr=subprocess.STDOUT)
            limite = time.monotonic() + config["espera_segundos"]
            while True:
                if proceso.poll() is not None:
                    raise RuntimeError(
                        "El servidor se detuvo. Revisá logs/servidor.txt.")
                if disponible():
                    break
                if time.monotonic() >= limite:
                    raise RuntimeError(
                        "La carga superó el tiempo de espera.")
                time.sleep(1)

        subprocess.run(
            [sys.executable, str(BASE / config["asistente"])],
            check=True)
    finally:
        if proceso is not None and proceso.poll() is None:
            print("Deteniendo el modelo iniciado por este programa...")
            proceso.terminate()
            try:
                proceso.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proceso.kill()
                proceso.wait()
        elif proceso is None:
            print("El servidor que ya estaba abierto sigue funcionando.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nArranque interrumpido.")
        sys.exit(130)
    except Exception as error:
        print("No se pudo iniciar LA CAJA:", error)
        sys.exit(1)
