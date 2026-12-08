# Instalación de LA CAJA — fase 1

## Requisitos

Termux instalado desde una fuente oficial compatible.
Internet durante la preparación; las consultas posteriores son locales.
No requiere root.

## 1. Restaurar el código

Extraer el respaldo de código en ~/la-caja.
Debe contener iniciar.py, requirements.txt, core/assistant,
core/knowledge y config/settings.json y config/versiones.json.

Los modelos, documentos personales e índices se restauran aparte.
Esta guía presupone una carpeta nueva, sin un clon previo de llama.cpp.

## 2. Preparar dependencias en Termux

    pkg update && pkg upgrade
    pkg install python git sqlite clang cmake make pkg-config curl libandroid-spawn
    python -m pip install -r ~/la-caja/requirements.txt

## 3. Compilar la revisión probada

    mkdir -p ~/la-caja/core/llm ~/la-caja/logs
    cd ~/la-caja/core/llm
    git clone https://github.com/ggml-org/llama.cpp.git
    cd llama.cpp
    git checkout --detach 5c28615b8266246ce5859320fad5ca622682e4aa
    cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
    cmake --build build --config Release -j 2 --target llama-cli llama-server llama-bench

llama.cpp utiliza licencia MIT. Conservar su archivo LICENSE.

## 4. Obtener el modelo probado

    mkdir -p ~/la-caja/models
    cd ~/la-caja/models
    curl -fL -C - --retry 3 -o Qwen3-1.7B-Q4_K_M.gguf "https://huggingface.co/bartowski/Qwen_Qwen3-1.7B-GGUF/resolve/main/Qwen_Qwen3-1.7B-Q4_K_M.gguf"
    echo "72c5c3cb38fa32d5256e2fe30d03e7a64c6c79e668ad84057e3bd66e250b24fb  Qwen3-1.7B-Q4_K_M.gguf" | sha256sum -c -

No continuar si la comprobación no dice OK.
La URL puede cambiar de contenido; la huella fija identifica el archivo probado.
La cuantización es de Bartowski; el modelo original es de Qwen.

## 5. Preparar y arrancar

    mkdir -p ~/la-caja/knowledge/documents ~/la-caja/knowledge/index
    python ~/la-caja/iniciar.py

Guardar documentos en knowledge/documents.
Admite TXT/Markdown UTF-8, JSON, CSV y PDF con texto extraíble.
No hace OCR. El índice se actualiza al arrancar.

## Comandos

- /doc pregunta: consulta documental con referencias.
- /general pregunta: conocimiento general, sin respaldo documental.
- /limpiar: limpia la conversación temporal.
- /salir: sale y apaga el servidor si lo inició este arranque.

Si se reutiliza un servidor que ya estaba abierto, no se apaga al salir.
El endpoint está restringido a 127.0.0.1:8080.
Las rutas y parámetros activos están en config/settings.json.

## Recuperación

Si falla la carga, revisar logs/servidor.txt.
Si falla un documento, corregirlo y ejecutar otra vez el arranque.
La base de datos es generada: conservar siempre los documentos originales.
No cambiar políticas de seguridad ni utilizar root como solución.

## Límites de validación

Probado en Moto G84, Android 15, LineageOS 22.2.
No se ha ejecutado todavía esta guía completa en un entorno limpio.
Los paquetes de Termux no están fijados por versión; la reproducción exacta
del entorno requiere conservar sus paquetes y versiones.
No hay fuentes críticas aprobadas para primeros auxilios o supervivencia.
