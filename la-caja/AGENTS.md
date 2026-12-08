# Reglas de LA CAJA

- Idioma principal: español. Funciones esenciales locales, sin inferencia remota ni suscripciones.
- Trabajar por etapas verificadas; nunca presentar una prueba de PC como validación Android.
- No asumir root. No usar `su`, flashear, borrar datos, modificar bootloader/particiones ni desactivar seguridad.
- Solicitar intervención para autorización USB o instalación interactiva cuando corresponda.
- No registrar documentos personales, modelos, índices, conversaciones ni informes privados en Git.
- Centralizar configuración en `config/`. Resolver rutas relativas desde la raíz del proyecto.
- No implementar voz, interfaz, navegación ni multimedia durante la fase 1.
- Las fuentes médicas y de supervivencia deben tener validación explícita. No presentar texto generado como procedimiento documentado.
- Documentar mediciones reales, fallos y pendientes. No inventar métricas o compatibilidad.

## Prioridad vigente: prototipo utilizable

- Fase 1 cerrada como prototipo; el trabajo activo es la fase 2, voz offline.
- Priorizar avances funcionales perceptibles y reducir intervenciones manuales.
- No repetir pruebas satisfactorias salvo cambios relevantes, fallos o riesgos concretos.
- Probar únicamente el comportamiento nuevo o afectado; documentar límites en vez de convertir optimizaciones en bloqueos.
- La evidencia ejecutada por el usuario es válida si se registra su origen y alcance.
- No exigir reinstalar Android o Termux, más benchmarks o sensores para reabrir el cierre del prototipo.
- Mantener inferencia y voz esenciales locales, sin root ni debilitamiento de seguridad.
- Las consultas críticas no están habilitadas como función confiable mientras no existan fuentes aprobadas. El filtro de palabras actual no garantiza detectar todas esas consultas.
- No introducir micrófono permanente ni ejecución de órdenes reconocidas sin diseño y autorización específicos.
