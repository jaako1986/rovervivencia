# Mediciones iniciales de LA CAJA

Resultados comunicados por el usuario; pruebas en Moto G84, Android 15, LineageOS 22.2, Termux ARM64.
Motor: llama.cpp commit 5c28615. Modelo: Qwen3 1.7B Q4_K_M de Bartowski.
Configuracion: CPU, 4 hilos, contexto 2048; servidor con razonamiento desactivado.

- Benchmark: procesamiento 34.30 +/- 0.09 tokens/s; generacion 9.94 +/- 0.01 tokens/s.
- Proceso CLI: memoria maxima aproximada 2345 MiB.
- Seis ejecuciones CLI: carga y respuesta entre 10.16 y 12.55 segundos.
- Servidor: 43 consultas en unos 10 minutos; promedio 14.22 segundos por consulta.
- Primeras 5 consultas: 14.47 s; ultimas 5: 14.03 s.
- Prueba de respuesta progresiva: primer texto visible 0.53 s; total 7.47 s, con modelo cargado.
- Conversacion: recordo el nombre dentro de la misma sesion.
- Prueba offline: respuesta correcta comunicada tras indicar modo avion; estado de radios no registrado.

Pendientes: carga aislada, temperatura, consumo sin cargador, biblioteca documental y asistente con fuentes.
Los tiempos dependen de la longitud de pregunta y respuesta. Estas pruebas no garantizan estabilidad prolongada.

Prueba de bateria sin cargador: 40 % inicial, 36 % final, 609.3 segundos de consultas continuas con pantalla encendida. Caida: 4 puntos porcentuales; equivalente aproximado: 23.6 puntos/h. Medicion gruesa del telefono completo, no del modelo aislado. Temperatura no registrada.
Observacion tras la prueba de bateria: apenas tibio al tacto. Temperatura no medida con sensor.

Biblioteca validada con documentos ficticios: TXT, Markdown, JSON, CSV y PDF con texto extraible.
PDF: respuesta correcta con fuente y pagina 2.
Indice: incorporacion, modificacion, deteccion sin cambios y eliminacion verificadas.
Asistente: respuesta documental, referencias existentes, reconocimiento de dato ausente y busqueda sin resultados verificados.
Consulta documental offline: cuatro silbatos, fuente prueba.md; resultado confirmado por el usuario tras solicitar modo avion, Wi-Fi apagado y sin cable.
Pendientes: arranque e instalacion reproducibles, tiempo de carga aislado, temperatura por sensor y validacion de fuentes criticas.

Arranque desde cero y salida con apagado del servidor verificados por el usuario.

Restauracion en carpeta separada validada: respaldo extraido, entorno Python nuevo con pypdf 7.3.0 y FTS5, llama.cpp reconstruido en la revision registrada y modelo existente verificado por SHA-256. El arranque cargo el modelo y respondio correctamente once pilas desde un documento nuevo. Se reutilizo el sistema Termux y el archivo GGUF; no fue una reinstalacion completa del dispositivo.

Prueba con documento real: tipos de nudos.md. Se corrigieron los fragmentos Markdown para conservar secciones completas y se eliminó el recorte adicional del asistente. Una consulta inicial recuperó el resumen equivocado y produjo una respuesta insuficiente con una revisión no respaldada por el fragmento esperado. Tras priorizar títulos mencionados en la pregunta, el asistente reprodujo correctamente los cinco pasos y la revisión final de la vuelta de escota, citando la fuente. Esta prueba no constituye validación técnica del manual.
