import argparse
import csv
import hashlib
import io
import json
import pathlib
import sqlite3

BASE = pathlib.Path(__file__).resolve().parents[2]
AJUSTES = json.loads((BASE / "config/settings.json").read_text())
DOCUMENTOS = BASE / AJUSTES["documents"]
INDICE = BASE / AJUSTES["index"]
FORMATOS = {".txt", ".md", ".pdf", ".json", ".csv"}


def fragmentar(texto, markdown):
    if markdown:
        import re
        categoria = ""
        for seccion in re.split(r"(?m)(?=^#{1,2}[ \t]+)", texto):
            seccion = seccion.strip()
            if not seccion:
                continue
            if seccion.startswith("# "):
                categoria = seccion.splitlines()[0]
                yield seccion
            else:
                yield (categoria + "\n\n" + seccion).strip()
    else:
        for inicio in range(0, len(texto), 700):
            fragmento = texto[inicio:inicio + 800].strip()
            if fragmento:
                yield fragmento

def extraer(archivo):
    if archivo.suffix.lower() == ".pdf":
        from pypdf import PdfReader
        lector = PdfReader(archivo)
        if lector.is_encrypted:
            raise ValueError("PDF protegido: no se incorporó")
        return [(n, p.extract_text() or "")
                for n, p in enumerate(lector.pages, 1)]
    texto = archivo.read_text(encoding="utf-8-sig")
    if archivo.suffix.lower() == ".json":
        texto = json.dumps(json.loads(texto), ensure_ascii=False, indent=2)
    elif archivo.suffix.lower() == ".csv":
        texto = "\n".join(" | ".join(fila)
                          for fila in csv.reader(io.StringIO(texto)))
    return [(None, texto)]

def abrir():
    INDICE.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(INDICE)
    c.execute("""CREATE TABLE IF NOT EXISTS archivos (
        fuente TEXT PRIMARY KEY, huella TEXT NOT NULL)""")
    c.execute("""CREATE VIRTUAL TABLE IF NOT EXISTS biblioteca
        USING fts5(fuente UNINDEXED, pagina UNINDEXED, texto)""")
    return c

def quitar(c, fuente):
    c.execute("DELETE FROM biblioteca WHERE fuente=?", (fuente,))
    c.execute("DELETE FROM archivos WHERE fuente=?", (fuente,))

def indexar(c):
    if not DOCUMENTOS.is_dir():
        raise ValueError("No existe la carpeta de documentos")
    presentes = set()
    errores = 0
    for archivo in sorted(DOCUMENTOS.rglob("*")):
        if archivo.is_symlink() or not archivo.is_file():
            continue
        if not archivo.resolve().is_relative_to(DOCUMENTOS.resolve()):
            continue
        if archivo.suffix.lower() not in FORMATOS:
            continue
        fuente = archivo.relative_to(DOCUMENTOS).as_posix()
        presentes.add(fuente)
        try:
            if archivo.stat().st_size > 50 * 1024 * 1024:
                raise ValueError("Supera el límite inicial de 50 MiB")
            huella = hashlib.sha256(b"fragmentos-v2\0" + archivo.read_bytes()).hexdigest()
            anterior = c.execute(
                "SELECT huella FROM archivos WHERE fuente=?", (fuente,)
            ).fetchone()
            if anterior and anterior[0] == huella:
                print("Sin cambios:", fuente)
                continue
            paginas = extraer(archivo)
            if not any(texto.strip() for _, texto in paginas):
                raise ValueError("Sin texto extraíble; no se realiza OCR")
            with c:
                quitar(c, fuente)
                for pagina, texto in paginas:
                    for fragmento in fragmentar(
                            texto, archivo.suffix.lower() == ".md"):
                        if fragmento:
                            c.execute(
                                "INSERT INTO biblioteca VALUES (?,?,?)",
                                (fuente, pagina, fragmento))
                c.execute("INSERT INTO archivos VALUES (?,?)",
                          (fuente, huella))
            print("Incorporado:", fuente)
        except Exception as error:
            with c:
                quitar(c, fuente)
            errores += 1
            print("ERROR:", fuente, "-", error)
    guardados = c.execute("SELECT fuente FROM archivos").fetchall()
    for (fuente,) in guardados:
        if fuente not in presentes:
            with c:
                quitar(c, fuente)
            print("Quitado del índice:", fuente)
    print("Documentos indexados:",
          c.execute("SELECT count(*) FROM archivos").fetchone()[0])
    return errores

def buscar(c, consulta):
    expresion = '"' + consulta.replace('"', '""') + '"'
    filas = c.execute(
        """SELECT fuente,pagina,texto FROM biblioteca
           WHERE biblioteca MATCH ? ORDER BY bm25(biblioteca) LIMIT 5""",
        (expresion,)).fetchall()
    for fuente, pagina, texto in filas:
        print("\nFuente:", fuente,
              "| Página: " + str(pagina) if pagina else "")
        print(texto)
    if not filas:
        print("Sin resultados")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("accion", choices=["indexar", "buscar"])
    parser.add_argument("consulta", nargs="?")
    args = parser.parse_args()
    if args.accion == "buscar" and not args.consulta:
        parser.error("Indicá el texto que querés buscar")
    with abrir() as conexion:
        if args.accion == "indexar":
            errores = indexar(conexion)
            if errores:
                raise SystemExit(1)
        else:
            buscar(conexion, args.consulta)

if __name__ == "__main__":
    main()
