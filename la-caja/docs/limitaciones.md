# Limitaciones conocidas y trabajo pospuesto

## Información y biblioteca

- La búsqueda léxica con FTS5 no comprende todos los sinónimos, errores ortográficos o preguntas ambiguas. Prioriza títulos Markdown nombrados y utiliza un único fragmento.
- La coincidencia de una cita solo comprueba que la referencia exista, no la correspondencia semántica de cada afirmación.
- Se observó una respuesta con revisión no respaldada al recuperar un resumen en vez del procedimiento. El caso se corrigió y probó priorizando el título específico. No se generaliza esa prueba a todos los documentos.
- Markdown conserva secciones. Otros formatos aún utilizan fragmentos por longitud; el asistente rechaza secciones de más de 2400 caracteres. No hay presupuesto exacto de tokens para todos los textos.
- No hay OCR ni PDF protegido. Los textos de entrada deben ser UTF-8. El límite inicial de archivo es 50 MiB.
- La conversación es temporal y limitada. Las respuestas pueden alcanzar el máximo de tokens; se muestra un aviso.
- El indexador retira del índice una versión que falla al extraerse. Los originales no se borran.
- No existe un mecanismo completo de aprobación documental ni garantías contra instrucciones maliciosas en documentos. No tratar el prototipo como fuente autorizada para procedimientos críticos.
- El filtro de consultas críticas utiliza términos y solo está en /doc. /general no lo aplica. No habilitar uso médico o de supervivencia confiable sobre esa base.

## Dispositivo y reproducción

- SoC pendiente de confirmación directa; RAM, ABI y versión Android sí fueron observadas.
- Restauración probada con nuevo entorno Python y motor recompilado en el mismo Termux, reutilizando modelo y paquetes de sistema.
- No se han medido temperatura CPU, carga aislada ni estabilidad de horas con Android administrando procesos en segundo plano.
- Caída de batería de cuatro puntos en 609,3 s con pantalla encendida: estimación gruesa del teléfono completo. No es autonomía certificada.
- La voz de fase 2 está pendiente de validación Android; su integración no debe romper el uso por texto.

## Pospuesto sin bloquear el prototipo

Más benchmarks, embeddings, optimización de batería/RAM, sensores térmicos, memoria permanente, corpus adversarial, instalación multiplataforma y cambio de modelo sin evidencia de necesidad.

## Reabrir una prueba cuando

Un cambio afecte su comportamiento, aparezca un fallo concreto o se amplíe el alcance. No repetir pruebas satisfactorias para volver a demostrar la misma función.
