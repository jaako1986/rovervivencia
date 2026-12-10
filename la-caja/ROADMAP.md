# Hoja de ruta

## Fase 1 — cerrada como prototipo funcional

- [x] Modelo local y conversación en español en el Motorola.
- [x] Ingesta e índice incremental TXT/MD/JSON/CSV/PDF textual.
- [x] Respuestas documentales con fuentes y página PDF.
- [x] Casos de dato ausente y búsqueda sin resultados.
- [x] Funcionamiento sin internet y sin PC, confirmado por el usuario.
- [x] Mediciones iniciales, guía y respaldo versionado.
- [x] Restauración en carpeta separada, entorno Python nuevo y reconstrucción de la revisión probada.
- [x] Arranque, reutilización y apagado del servidor iniciado por el programa.

No quedan validaciones imprescindibles bloqueantes dentro del alcance del prototipo. Ver docs/cierre-fase-1.md y docs/limitaciones.md.

## Fase 2 — activa: voz offline

- [x] Escuchar una frase en español sintetizada localmente.
- [x] Lectura opcional de respuestas y fuentes, con posibilidad de desactivarla.
- [x] Captura explícita de audio y transcripción local en español.
- [ ] Pregunta hablada → consulta local → respuesta hablada.

Salida de voz y transcripción individual confirmadas en el Motorola. Comando /preguntar implementado y pendiente de despliegue y una consulta completa. No repetir las pruebas individuales aprobadas.

## Fases posteriores

3. Herramientas Android, sensores y órdenes autorizadas.
4. Interfaz Flutter: Auto, Outdoor y Asistente.
5. Mapas offline, navegación y multimedia.
6. Optimización energética y recuperación prolongada.
7. Montaje y alimentación en vehículo.

Reabrir pruebas solo por cambios relevantes o fallos concretos. No condicionar avances funcionales a optimizaciones no críticas.
