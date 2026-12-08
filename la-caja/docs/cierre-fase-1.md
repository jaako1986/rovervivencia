# Cierre de fase 1 — prototipo funcional

## Decisión

Se acepta y cierra la primera fase con alcance de prototipo utilizable. La instrucción vigente prioriza progreso funcional y evita repetir pruebas aprobadas. No quedan validaciones esenciales bloqueantes para iniciar voz offline.

La evidencia procede de comandos ejecutados por el usuario y resultados compartidos en la conversación. No se presenta como ejecución directa del agente ni como certificación de exactitud universal.

| Criterio original | Evidencia aceptada |
| --- | --- |
| 1. Inferencia en Motorola | llama.cpp compilado para Android aarch64; Qwen3 Q4_K_M verificado por SHA-256; respuestas locales |
| 2. Conversación en español | Respuestas en español y recuerdo del nombre dentro de una sesión |
| 3. Incorporación de documentos | TXT, MD, JSON, CSV y PDF textual; actualización, sin cambios y retirada del índice |
| 4. Respuestas con documentos | Inventarios ficticios y archivo real tipos de nudos.md |
| 5. Fuentes | Archivo citado; PDF con página 2; procedimiento de vuelta de escota con sección completa |
| 6. Modo avión | Consulta documental correcta tras solicitar modo avión y Wi-Fi apagado; confirmada por el usuario |
| 7. Sin PC | Uso en Termux, sin cable y prueba de batería autónoma |
| 8. Rendimiento documentado | Aproximadamente 9–10 tokens/s, RSS máximo aproximado 2345 MiB; 43 consultas en unos diez minutos; primer texto visible 0,53 s con modelo cargado |
| 9. Instalación y ejecución reproducibles | Guía, revisión completa y huella del modelo; restauración del respaldo en otra carpeta, entorno Python nuevo, reconstrucción del motor y consulta de once pilas con fuente restauracion.txt |

## Alcance de la reproducción

Se reutilizaron Android, Termux, sus paquetes de sistema y el archivo GGUF comprobado. No se reinstaló el teléfono ni Termux. Esta limitación no bloquea la aceptación del prototipo; queda documentada para futuros despliegues.

La corrección posterior de recuperación por títulos fue probada con el procedimiento real de vuelta de escota y respaldada en Git. No se repite toda la instalación por ese cambio localizado.

## Validaciones que quedan, pero no bloquean

- Tiempo de carga aislado y repetición estadística del primer texto.
- Sensores térmicos, autonomía a largo plazo y comportamiento con pantalla apagada.
- Reinstalación completa de Termux, fijación de todos los paquetes y otros dispositivos.
- Corpus amplio, búsquedas ambiguas, errores de formato y pruebas adversariales.

## Condición de seguridad mantenida

No se usó root, flasheo ni desactivación de mecanismos Android. La inferencia escucha en loopback. La biblioteca puede consultarse sin el modelo.

No hay fuentes críticas aprobadas. Las recomendaciones médicas o de supervivencia no forman parte de la función aceptada. El filtro de términos y la comprobación sintáctica de citas son limitados; no se declaran garantías de seguridad ni de fundamentación completa.
