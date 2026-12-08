# Fase 2 — primer incremento: síntesis local

Estado: implementación inicial preparada en GitHub; prueba audible en el Motorola pendiente.

## Decisión provisional

eSpeak NG, empaquetado como espeak por Termux, permite comenzar con voz española ligera sin un modelo neuronal adicional. Su voz es básica y puede sonar robótica. mpv reproduce el WAV mediante AAudio. Son componentes separados y reemplazables.

Piper sigue como candidato para mejorar naturalidad; whisper.cpp para reconocimiento local. No se necesitan para cerrar la fase 1 ni para esta primera salida de voz.

## Primera intervención en el Motorola

En Termux y con conexión solo para descargar paquetes:

    pkg install -y espeak mpv
    motor=$(command -v espeak-ng || command -v espeak)
    "$motor" -v es -s 160 -w "$TMPDIR/la-caja-voz.wav" "Hola. Soy la Caja. Mi voz se genera en este teléfono."
    mpv --no-config --no-video --ao=aaudio "$TMPDIR/la-caja-voz.wav"

Alternativamente, una vez copiado el script al teléfono:

    bash ~/la-caja/scripts/android/probar-voz.sh

La síntesis y reproducción usan solo archivos locales; no llaman a servidores. No se solicita micrófono ni acceso root. Se requiere una única confirmación audible, sin repetir las pruebas del motor de lenguaje.

## Siguientes incrementos

1. Lectura opcional de respuestas conservando fuente y modo documental/general.
2. Captura mediante acción explícita y transcripción offline.
3. Conectar pregunta hablada y respuesta hablada; sin ejecución automática de órdenes.

## Fuentes técnicas

- Paquete espeak de Termux, basado en eSpeak NG: https://github.com/termux/termux-packages/blob/master/packages/espeak/build.sh
- Paquete mpv de Termux y soporte AAudio: https://github.com/termux/termux-packages/blob/master/packages/mpv/build.sh

Los paquetes identifican licencias GPL-2.0 para espeak y GPL-2.0-or-later para mpv. Verificar y conservar avisos si se redistribuyen binarios. No se adopta una licencia para el código propio en nombre del usuario.
