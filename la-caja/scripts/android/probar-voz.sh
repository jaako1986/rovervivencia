#!/data/data/com.termux/files/usr/bin/bash
# Primera salida de voz; no invoca el modelo de lenguaje ni usa el micrófono.
set -euo pipefail

pkg install -y espeak mpv
motor="$(command -v espeak-ng || command -v espeak || true)"
if [ -z "$motor" ]; then
    printf '%s\n' 'No se encontró el sintetizador después de instalarlo.' >&2
    exit 1
fi
temporal="$(mktemp -d)"
trap 'rm -f -- "$temporal/voz.wav"; rmdir -- "$temporal"' EXIT
"$motor" -v es -s 160 -w "$temporal/voz.wav" \
    'Hola. Soy la Caja. Mi voz se genera en este teléfono.'
mpv --no-config --no-video --ao=aaudio --really-quiet -- "$temporal/voz.wav"
printf '%s\n' 'Reproducción terminada. Confirmá si escuchaste la frase.'
