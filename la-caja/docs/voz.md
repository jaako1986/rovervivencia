# Fase 2 — respuestas habladas

## Estado

- Primera frase de eSpeak NG + mpv confirmada audible por el usuario en el Motorola: voz masculina robótica en español.
- Integración instalada en el Motorola. El usuario confirmó escuchar la respuesta y la fuente después de activar /voz si. Salida de voz aceptada para el prototipo; no se repite esta prueba sin cambios relevantes.
- La fase 1 sigue cerrada. No se vuelven a medir modelo, batería ni biblioteca por añadir salida de voz.

## Uso después de instalar

    python ~/la-caja/iniciar.py

Dentro del asistente:

- /voz si: activa lectura de las siguientes respuestas.
- /voz no: desactiva lectura.
- /voz: muestra el estado.
- /doc pregunta y /general pregunta: conservan texto y fuentes en pantalla.

El audio identifica si la respuesta es documental o conocimiento general. Solo se leen respuestas documentales después de la comprobación de referencias ya existente. Se nombran los archivos y páginas citados. Si hay truncamiento, también se advierte por voz. La síntesis no aumenta la confiabilidad semántica del modelo.

Ante un fallo de audio se desactiva la voz, se mantiene el texto y se permite reactivarla. La preferencia cambia en la sesión; por defecto cada arranque comienza sin voz. La configuración inicial, idioma y velocidad están en el objeto voz de config/settings.json.

La reproducción es sincrónica: espera a que termine la frase antes de volver a pedir entrada. Los avisos de búsqueda, errores y menú permanecen por texto en este incremento. No se usa el micrófono ni se ejecutan órdenes reconocidas.

## Despliegue desde la PC por ADB inalámbrico

Actualizar el repositorio con git pull --ff-only. Enviar únicamente estos cuatro archivos a una misma carpeta de Descargas del teléfono, por ejemplo /sdcard/Download/la-caja-voz:

- core/assistant/consola.py
- core/voice/voz.py
- tests/test_voz.py
- scripts/android/instalar_voz.py

En Termux, salir antes del asistente y ejecutar:

    python ~/storage/downloads/la-caja-voz/instalar_voz.py && python ~/la-caja/iniciar.py

El instalador comprueba que la consola corresponda a la versión anterior conocida o a esta actualización. Guarda copia en logs/antes-voz-*. Conserva el resto de la configuración, modelos, documentos e índice. Ejecuta automáticamente ocho pruebas focalizadas sin modelo ni audio; si fallan, restaura los archivos anteriores. Estas pruebas no sustituyen la primera respuesta audible real.

Única validación manual del incremento: activar /voz si, hacer una consulta y confirmar que se escuchó junto con su procedencia. No repetir toda la fase 1.

## Implementación y dependencias

eSpeak NG (paquete espeak de Termux) genera un WAV en un directorio temporal privado y mpv lo reproduce mediante AAudio. El texto va por entrada estándar; no se interpola en comandos de shell. Los temporales se eliminan después de reproducir o si hay un error. No se llama a servicios externos ni se requiere root.

Los paquetes ya se instalaron y se escucharon en el Motorola. En una instalación nueva:

    pkg install -y espeak mpv

Piper sigue como candidato para mejorar naturalidad; whisper.cpp para reconocimiento local. No se necesita ninguno para la salida de voz inicial.

## Fuentes técnicas

- https://github.com/termux/termux-packages/blob/master/packages/espeak/build.sh
- https://github.com/termux/termux-packages/blob/master/packages/mpv/build.sh

Los paquetes identifican licencias GPL-2.0 para espeak y GPL-2.0-or-later para mpv. Conservar los avisos si se redistribuyen binarios. No se adopta una licencia para el código propio en nombre del usuario.
