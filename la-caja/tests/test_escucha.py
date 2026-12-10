"""Comprueba únicamente el reconocimiento y su ruta de consulta; no usa micrófono ni red."""
import ast
import contextlib
import importlib.util
import io
import pathlib
import subprocess
import tempfile
import unittest
from unittest import mock

BASE = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("escucha_prueba", BASE / "core/voice/escucha.py")
modulo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(modulo)


def funcion_preguntar(voz):
    arbol = ast.parse((BASE / "core/assistant/consola.py").read_text(encoding="utf-8"))
    funcion = next(n for n in arbol.body if isinstance(n, ast.FunctionDef)
                   and n.name == "preguntar_hablando")
    entorno = {"escucha": voz, "documentos": mock.Mock(), "general": mock.Mock()}
    exec(compile(ast.Module(body=[funcion], type_ignores=[]), "consola.py", "exec"), entorno)
    return entorno["preguntar_hablando"], entorno


class PruebasEscucha(unittest.TestCase):
    def test_no_permite_microfono_sin_limite(self):
        for segundos in (0, -1, 16):
            with self.assertRaises(ValueError):
                modulo.EscuchaLocal(BASE, {"segundos": segundos})

    def test_no_inicia_otra_grabacion_si_esta_ocupado(self):
        escucha = modulo.EscuchaLocal(BASE)
        with mock.patch.object(escucha, "comprobar"), \
             mock.patch.object(escucha, "_estado", return_value={"isRecording": True}), \
             mock.patch.object(escucha, "_api") as api:
            with self.assertRaises(RuntimeError):
                escucha.grabar_y_transcribir()
        api.assert_not_called()

    def test_no_detiene_grabacion_ajena(self):
        escucha = modulo.EscuchaLocal(BASE)
        with mock.patch.object(escucha, "_estado",
                               return_value={"isRecording": True, "outputFile": "/otra/grabacion.m4a"}), \
             mock.patch.object(escucha, "_api") as api:
            escucha._detener_si_propio(pathlib.Path("/propia/pregunta.m4a"))
        api.assert_not_called()

    def test_rechaza_estado_api_desconocido(self):
        escucha = modulo.EscuchaLocal(BASE)
        with mock.patch.object(escucha, "_api", return_value='{"error":"sin permiso"}'):
            with self.assertRaises(RuntimeError):
                escucha._estado()

    def _transcribir(self, texto):
        with tempfile.TemporaryDirectory() as temporal:
            base = pathlib.Path(temporal)
            entrada = base / "entrada.m4a"
            entrada.write_bytes(b"audio simulado")
            escucha = modulo.EscuchaLocal(base)
            def ejecutar(argumentos, **opciones):
                if "-of" in argumentos:
                    destino = pathlib.Path(argumentos[argumentos.index("-of") + 1])
                    destino.with_suffix(".txt").write_text(texto, encoding="utf-8")
                return subprocess.CompletedProcess(argumentos, 0)
            with mock.patch.object(modulo.subprocess, "run", side_effect=ejecutar) as proceso:
                resultado = escucha.transcribir(entrada)
            for llamada in proceso.call_args_list:
                self.assertFalse(llamada.kwargs.get("shell", False))
                self.assertEqual(llamada.kwargs["stdin"], subprocess.DEVNULL)
            wav = pathlib.Path(proceso.call_args_list[0].args[0][-1])
            self.assertFalse(wav.parent.exists())
            return resultado

    def test_transcripcion_normaliza_lineas_y_limpia_temporales(self):
        self.assertEqual(self._transcribir("  Para qué sirve\nla vuelta de escota. "),
                         "Para qué sirve la vuelta de escota.")

    def test_evento_sin_habla_no_es_pregunta(self):
        self.assertEqual(self._transcribir("[Música]"), "")

    def test_transcripcion_de_comando_es_solo_dato_documental(self):
        escucha = mock.Mock()
        escucha.grabar_y_transcribir.return_value = "/salir"
        preguntar, entorno = funcion_preguntar(escucha)
        with contextlib.redirect_stdout(io.StringIO()):
            preguntar()
        entorno["documentos"].assert_called_once_with("/salir")
        entorno["general"].assert_not_called()

    def test_general_solo_por_modo_explicito(self):
        escucha = mock.Mock()
        escucha.grabar_y_transcribir.return_value = "Qué es una brújula"
        preguntar, entorno = funcion_preguntar(escucha)
        with contextlib.redirect_stdout(io.StringIO()):
            preguntar("general")
        entorno["general"].assert_called_once_with("Qué es una brújula")
        entorno["documentos"].assert_not_called()

    def test_sin_pregunta_no_consulta_modelo(self):
        escucha = mock.Mock()
        escucha.grabar_y_transcribir.return_value = ""
        preguntar, entorno = funcion_preguntar(escucha)
        with contextlib.redirect_stdout(io.StringIO()):
            preguntar()
        entorno["documentos"].assert_not_called()
        entorno["general"].assert_not_called()

    def test_error_de_grabacion_no_envia_consulta(self):
        escucha = mock.Mock()
        escucha.grabar_y_transcribir.side_effect = RuntimeError("micrófono no disponible")
        preguntar, entorno = funcion_preguntar(escucha)
        with self.assertRaises(RuntimeError):
            preguntar()
        entorno["documentos"].assert_not_called()
        entorno["general"].assert_not_called()


if __name__ == "__main__":
    unittest.main()
