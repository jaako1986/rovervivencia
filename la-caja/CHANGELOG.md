# Cambios

## Preguntas habladas locales

- Captura de ocho segundos y primera transcripción en español confirmadas por el usuario; 5,8 s en ese caso.
- Se integra /preguntar para documentos y /preguntar general para conocimiento del modelo.
- La transcripción se usa como pregunta, nunca se interpreta como comando de control.
- Grabación explícita y limitada, temporales privados, protección de grabaciones ajenas y conservación de la entrada escrita.
- Instalador con copia anterior y diez pruebas focalizadas automáticas; pendiente de despliegue y de validar el recorrido hablado completo.


## Respuestas habladas opcionales

- Primera salida de voz confirmada audible por el usuario en Android.
- Se agregan /voz si, /voz no y /voz; se conservan respuestas, fuentes y páginas en pantalla y en la lectura documental.
- La síntesis y reproducción son locales; no se invoca shell con texto del modelo. Audios temporales privados con limpieza automática.
- Los errores de audio desactivan la voz y conservan el uso por texto.
- Instalador con respaldo y ocho pruebas focalizadas automáticas; restaura archivos si las pruebas fallan.
- Integración pendiente de desplegar y validar con una respuesta audible real; no se declaran pruebas ejecutadas en esta sesión.

## Cierre de fase 1 e inicio de fase 2

- Se acepta el prototipo con evidencia Android ya obtenida, incluida restauración en carpeta separada y uso del manual de nudos.
- Se actualizan README, hoja de ruta, reglas de trabajo y limitaciones conocidas.
- Se posponen mediciones y optimizaciones no esenciales; se prohíben repeticiones sin justificación.
- Se prepara una primera salida de voz local con eSpeak NG y mpv, aún no validada en el Motorola.
- No se modifica el código del asistente validado ni se habilitan funciones críticas.

## Implementación inicial

- Diagnóstico ADB inalámbrico, Termux, llama.cpp ARM64 y Qwen3 1.7B Q4_K_M.
- Asistente en español con conocimiento general y consultas documentales.
- Índice incremental FTS5 para TXT, MD, JSON, CSV y PDF textual con páginas.
- Markdown por secciones y prioridad de títulos para recuperar procedimientos completos.
- Configuración centralizada, arranque/apagado y respaldos.
- Código del prototipo previamente publicado en a77c780.
