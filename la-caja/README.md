# LA CAJA

Prototipo funcional de asistente local para Android, probado en Moto G84 con Android 15 y LineageOS 22.2.

## Uso en Termux

    python ~/la-caja/iniciar.py

Comandos del asistente:

- /doc pregunta: consulta documentos indexados.
- /general pregunta: conocimiento general del modelo.
- /limpiar: borra la conversación temporal.
- /salir: termina el asistente.

Colocar documentos en knowledge/documents. El arranque actualiza el índice automáticamente. Admite TXT y Markdown UTF-8, JSON, CSV y PDF con texto extraíble.

El modelo funciona localmente. No necesita la computadora para responder.

## Estado

Probados: conversación, búsqueda documental, fuentes y páginas, actualización del índice, consulta offline, arranque y salida.

Las mediciones están en docs/rendimiento.md.

La fase 1 todavía no se considera cerrada: falta comprobar una instalación limpia, completar la revisión de licencias y centralizar todas las rutas configurables.

No hay documentación médica o de supervivencia aprobada. Las referencias existentes no garantizan que toda la respuesta sea correcta.

Los modelos, documentos personales, índices y registros privados quedan excluidos de Git.
