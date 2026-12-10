# LA CAJA

Asistente portátil offline, probado en Moto G84 con Android 15 y LineageOS 22.2.

**Fase 1 cerrada como prototipo funcional. Fase 2 iniciada: voz offline.**

## Usar el asistente en Termux

```bash
python ~/la-caja/iniciar.py
```

- `/doc pregunta`: consulta documentos indexados, con fuentes y páginas cuando están disponibles.
- `/general pregunta`: conocimiento del modelo sin respaldo documental, con conversación temporal.
- `/voz si` y `/voz no`: activan o desactivan la lectura de respuestas después de instalar la integración de voz.
- `/preguntar`: pregunta hablada para documentos; `/preguntar general` para conocimiento general, después de instalar el incremento de reconocimiento.
- `/limpiar`: borra la conversación temporal.
- `/salir`: sale y detiene el servidor si ese arranque lo inició.

Colocar documentos en `knowledge/documents`. El índice se actualiza al arrancar. Admite TXT y Markdown UTF-8, JSON, CSV y PDF con texto extraíble. La configuración activa es `config/settings.json`. La búsqueda directa, independiente del modelo, es:

```bash
python ~/la-caja/core/knowledge/indexar.py buscar "vuelta de escota"
```

## Estado y alcance

Los nueve criterios de aceptación de la fase 1 cuentan con evidencia de uso en el Motorola, comunicada por el usuario. Ver [cierre de fase 1](docs/cierre-fase-1.md), [limitaciones](docs/limitaciones.md), [instalación](docs/instalacion.md) y [mediciones](docs/rendimiento.md).

El cierre corresponde a un prototipo utilizable. No declara aptitud para emergencias ni producción. Las referencias existentes no garantizan que todas las afirmaciones estén respaldadas. No hay documentación médica o de supervivencia aprobada.

## Fase 2

Empezamos por síntesis de voz local con eSpeak NG, una voz ligera de calidad básica, y reproducción Android con mpv. La lectura de respuestas y fuentes ya fue escuchada en el Motorola. La primera transcripción local también fue correcta. El [recorrido completo con /preguntar](docs/voz.md) está implementado y pendiente de despliegue y validación integrada. Whisper.cpp y el modelo multilingüe base ya están compilados e instalados en el Motorola. Piper sigue como candidato para mejorar naturalidad.

Los modelos, documentos personales, índices, audios generados y registros privados no deben incorporarse a Git. Este repositorio no sincroniza automáticamente las instalaciones del teléfono ni de la PC.
