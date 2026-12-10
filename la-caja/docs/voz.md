# Fase 2 — voz offline

## Evidencia obtenida en el Motorola

- eSpeak NG + mpv: frase en español audible, con voz masculina robótica.
- /voz si: respuesta documental y fuente escuchadas por el usuario.
- Termux:API: grabación explícita limitada a ocho segundos y reproducción de la propia voz.
- whisper.cpp, preparado desde v1.9.6: compilación terminada y modelo ggml-base.bin verificado con la huella publicada.
- Primera transcripción local: «para que sirve la vuelta de escota», 5,8 segundos según el usuario. Es una medición individual, no un benchmark.

## Incremento actual

Integra captura y transcripción con el asistente. Implementado en GitHub, pendiente de despliegue y una pregunta hablada completa en Android. La fase 1 permanece cerrada.

### Uso una vez instalado

    python ~/la-caja/iniciar.py

Dentro del asistente:

- /voz si: lectura local de las respuestas siguientes.
- /voz no: modo silencioso.
- /voz: estado de la lectura.
- /preguntar: graba una pregunta y consulta documentos locales.
- /preguntar doc: equivalente explícito del anterior.
- /preguntar general: consulta el conocimiento general del modelo.
- /doc pregunta y /general pregunta: entrada escrita habitual.
- /salir: termina el asistente.

Al aparecer GRABANDO, hablar durante el límite configurado. Termux:API devuelve el control antes de terminar la grabación; el módulo espera su finalización. Se muestra «Escuché: …» y se consulta directamente, sin pedir una confirmación adicional. La transcripción nunca se interpreta como comando de control ni orden de Android. Para cambiar el modo o salir se usa entrada escrita.

La respuesta conserva el texto en pantalla. Si la voz está activa, también conserva la procedencia documental/general, fuentes, páginas y aviso de truncamiento. Los fallos de audio dejan disponible la entrada escrita. La síntesis no convierte una respuesta en información verificada.

### Configuración

Objeto reconocimiento de config/settings.json:

- motor y modelo: rutas relativas a la raíz del proyecto, o ajustes locales explícitos.
- segundos: ocho por defecto; entre tres y quince, nunca ilimitado.
- hilos: cuatro.
- timeout: 120 segundos para transcripción.
- version y modelo_sha1: procedencia del componente instalado.

Objeto voz: habilitada (false por defecto), idioma es, velocidad 160. Los cambios /voz si y /voz no duran durante la sesión.

## Privacidad y controles

- Captura solo tras /preguntar; no hay escucha permanente ni activación por palabra.
- Se requiere el permiso de micrófono de Android; no se concede automáticamente.
- Se consulta primero si hay otra grabación y se rechaza una segunda.
- El cierre explícito solo se intenta tras haber iniciado nuestra grabación y si el archivo activo coincide.
- Android recibe siempre un límite positivo aunque falle o se interrumpa el cliente.
- Los audios y el texto intermedio de cada pregunta quedan en temporales privados, eliminados al terminar o ante un error normal.
- Los procesos se invocan como listas de argumentos, sin shell, y no reciben el terminal como entrada. No hay solicitudes de red en captura, transcripción o síntesis.
- Las grabaciones de prueba hechas antes de integrar el módulo no se eliminan de manera automática.
- No hay acciones de sistema disparadas por la voz. Se conserva la exclusión de uso crítico no validado.

## Despliegue de este incremento

Con la copia de la PC actualizada por git pull --ff-only, enviar a una misma carpeta, por ejemplo /sdcard/Download/la-caja-escucha:

- core/assistant/consola.py
- core/voice/escucha.py
- tests/test_escucha.py
- scripts/android/instalar_escucha.py

Salir antes del asistente en el teléfono. En Termux:

    python ~/storage/downloads/la-caja-escucha/instalar_escucha.py && python ~/la-caja/iniciar.py

El instalador no descarga dependencias ni modelos: usa la síntesis, Termux:API, ffmpeg, whisper-cli y el modelo ya probados. Conserva la configuración existente, hace copia en logs/antes-escucha-* y ejecuta diez pruebas focalizadas automáticas sin micrófono, red ni modelo. Si fallan, restaura los archivos anteriores. No se declaran ejecutadas hasta obtener el resultado en el dispositivo.

Única validación manual pendiente: /voz si → /preguntar → decir la pregunta del nudo → escuchar respuesta y fuente. Esto comprobará la integración nueva; no requiere repetir benchmarks o reinstalaciones.

## Límites conocidos

Ventana fija de grabación; no hay detección completa de silencio. Se descartan eventos entre corchetes o paréntesis, pero Whisper puede transcribir mal o inventar texto en ruido/silencio. La consulta se muestra para que el usuario pueda detectar ese error. El nombre de un nudo u otra palabra técnica puede requerir entrada escrita.

La captura, transcripción y reproducción son sincrónicas. Dejar Termux visible. Permanecen pendientes interrupción más cómoda, tiempos menores y voz más natural; no bloquean el prototipo.

No hay documentación médica o de supervivencia aprobada. La búsqueda y las comprobaciones de citas mantienen sus límites de la fase 1.

## Preparación ya ejecutada

- Termux:API, desde el mismo canal de firma que Termux, y pkg install termux-api.
- ffmpeg.
- whisper.cpp desde la etiqueta v1.9.6, compilado con CMake, CPU y GGML_OPENMP=OFF.
- Modelo multilingüe ggml-base.bin, no base.en. Fuente:
  https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.bin
- SHA-1 publicado y comprobado: 465707469ff3a37a2b9b8d8f89f2f99de7299dac.
- Revisión completa del motor guardada por la preparación en logs/whisper-commit.txt.
- Conversión de audio a WAV mono de 16 kHz, PCM de 16 bits, antes de whisper-cli.

Piper sigue como candidato de calidad de voz; no se adopta para este incremento.

## Fuentes técnicas

- https://github.com/termux/termux-api
- https://github.com/termux/termux-api-package/blob/master/scripts/termux-microphone-record.in
- https://github.com/termux/termux-api/blob/master/app/src/main/java/com/termux/api/apis/MicRecorderAPI.java
- https://github.com/ggml-org/whisper.cpp/releases/tag/v1.9.6
- https://huggingface.co/ggerganov/whisper.cpp
- https://github.com/termux/termux-packages/blob/master/packages/espeak/build.sh
- https://github.com/termux/termux-packages/blob/master/packages/mpv/build.sh

Whisper.cpp y los modelos convertidos indican MIT. Los paquetes espeak y mpv identifican GPL-2.0 y GPL-2.0-or-later respectivamente; Termux:API, GPL-3.0. Conservar avisos si se redistribuyen. No se adopta una licencia para el código propio en nombre del usuario.
