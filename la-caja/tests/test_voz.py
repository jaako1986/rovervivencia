"""Pruebas del comportamiento nuevo de voz, sin modelo, audio ni red."""
import ast
import contextlib
import importlib.util
import io
import pathlib
import re
import subprocess
import unittest
from unittest import mock

BASE = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("voz_prueba", BASE / "core/voice/voz.py")
vozmod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vozmod)


def funcion_consola(nombre, entorno):
    arbol = ast.parse((BASE / "core/assistant/consola.py").read_text(encoding="utf-8"))
    funcion = next(n for n in arbol.body if isinstance(n, ast.FunctionDef) and n.name == nombre)
    modulo = ast.Module(body=[funcion], type_ignores=[])
    exec(compile(modulo, "consola.py", "exec"), entorno)
    return entorno[nombre]


class PruebasVoz(unittest.TestCase):
    def test_desactivada_no_inicia_audio(self):
        voz = vozmod.VozLocal()
        with mock.patch.object(vozmod.subprocess, "run") as ejecutar:
            voz.hablar("Una respuesta")
        ejecutar.assert_not_called()

    def test_general_conserva_aviso_de_procedencia(self):
        lectura = vozmod.texto_para_voz("**Hola** [F1]")
        self.assertIn("sin respaldo documental", lectura)
        self.assertNotIn("[F1]", lectura)
        self.assertNotIn("**", lectura)

    def test_documental_conserva_fuente_pagina_y_truncamiento(self):
        lectura = vozmod.texto_para_voz(
            "[F1] Hay dos.", ["prueba.pdf — página 2"], True)
        self.assertIn("Respuesta basada en documentos", lectura)
        self.assertIn("prueba.pdf — página 2", lectura)
        self.assertIn("incompleta", lectura)

    def test_texto_va_por_stdin_y_temporal_se_elimina(self):
        voz = vozmod.VozLocal()
        voz.motor = "/local/espeak"
        voz.reproductor = "/local/mpv"
        voz.habilitada = True
        texto = "Texto con $(comando) y ; comillas."
        with mock.patch.object(vozmod.subprocess, "run",
                               return_value=subprocess.CompletedProcess([], 0)) as ejecutar:
            voz.hablar(texto)
        sintesis, reproduccion = ejecutar.call_args_list
        self.assertIn(texto, sintesis.kwargs["input"])
        self.assertFalse(sintesis.kwargs.get("shell", False))
        self.assertFalse(reproduccion.kwargs.get("shell", False))
        self.assertNotIn(texto, sintesis.args[0])
        ruta = pathlib.Path(sintesis.args[0][sintesis.args[0].index("-w") + 1])
        self.assertFalse(ruta.parent.exists())
        self.assertIn("--no-config", reproduccion.args[0])
        self.assertIn("--ao=aaudio", reproduccion.args[0])

    def test_dependencias_ausentes_no_activan_voz(self):
        voz = vozmod.VozLocal()
        with mock.patch.object(vozmod.shutil, "which", return_value=None):
            with self.assertRaises(RuntimeError):
                voz.activar()
        self.assertFalse(voz.habilitada)

    def test_error_audio_no_sale_del_asistente(self):
        voz = mock.Mock(habilitada=True)
        voz.hablar.side_effect = RuntimeError("fallo de audio")
        funcion = funcion_consola("leer_respuesta", {"voz": voz})
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            funcion("La respuesta sigue en pantalla.")
        voz.desactivar.assert_called_once()
        self.assertIn("texto sigue disponible", salida.getvalue())

    def _documentos(self, respuesta):
        sqlite = mock.Mock()
        sqlite.connect.return_value = mock.MagicMock()
        entorno = {
            "re": re, "VACIAS": set(), "INDICE": mock.Mock(),
            "sqlite3": sqlite,
            "recuperar": mock.Mock(return_value=[("prueba.pdf", 2, "Hay dos altímetros.")]),
            "consultar": mock.Mock(return_value=(respuesta, False)),
            "leer_respuesta": mock.Mock(),
        }
        funcion = funcion_consola("documentos", entorno)
        with contextlib.redirect_stdout(io.StringIO()):
            funcion("cuantos altimetros")
        return entorno

    def test_cita_inexistente_no_se_lee_en_voz(self):
        entorno = self._documentos("[F99] Respuesta no verificable.")
        entorno["leer_respuesta"].assert_not_called()

    def test_respuesta_aceptada_lee_solo_fuente_citada(self):
        entorno = self._documentos("[F1] Hay dos altímetros.")
        entorno["leer_respuesta"].assert_called_once_with(
            "[F1] Hay dos altímetros.", ["prueba.pdf — página 2"], False)


if __name__ == "__main__":
    unittest.main()
