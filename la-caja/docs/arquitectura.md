# Arquitectura inicial

Todas las tecnologías son candidatas, no decisiones validadas.

| Capa | Candidato | Validación pendiente |
| --- | --- | --- |
| Entorno | Termux sobre Android | ABI, origen oficial, permisos y restricciones de procesos |
| Inferencia | llama.cpp | Compilación ARM64, licencia y rendimiento CPU |
| Modelo | Qwen3 1.7B GGUF Q4_K_M | Repositorio oficial, licencia, checksum, RAM y latencia |
| Recuperación | Python + SQLite FTS5 | Extensión FTS5 disponible, extracción e indexación incremental |
| Interacción | Terminal | Conversación local y fuentes verificables |

Voz, Flutter, navegación y multimedia quedan fuera de la fase actual. No instalar componentes candidatos antes del diagnóstico.

El proceso de inferencia deberá escuchar únicamente en loopback. Las rutas de `config/default.json` son relativas a la raíz del proyecto; `config/local.json` contendrá ajustes privados. Nunca depender del directorio desde el cual se invoca un comando.

La biblioteca conservará ruta relativa, huella del archivo, formato, página cuando exista y condición de validación de cada fuente. La eliminación y modificación de archivos deben reflejarse en el índice. FTS5 precede a cualquier evaluación de embeddings.

El asistente deberá separar respuesta documental de conocimiento del modelo, verificar que las referencias correspondan a fragmentos recuperados y abstenerse ante evidencia insuficiente. Ningún prompt garantiza por sí mismo ausencia de alucinaciones.

La documentación crítica debe poder consultarse sin el modelo. No se habilitan acciones Android durante esta etapa.
