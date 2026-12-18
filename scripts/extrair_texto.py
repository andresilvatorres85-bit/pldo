#!/usr/bin/env python3
"""Extrai o texto de todos os PDFs do repositório e gera um inventário.

Uso (na raiz do repositório):
    python3 scripts/extrair_texto.py [--origem "PLDO 2027"] [--destino texto]

Para cada PDF em --origem, grava um .txt com o mesmo caminho relativo em
--destino e escreve --destino/inventario.csv com páginas, tamanho, número de
palavras extraídas e um aviso para PDFs digitalizados (sem camada de texto),
que precisam de OCR antes de serem analisados.

Requer o utilitário `pdftotext`/`pdfinfo` (pacote poppler-utils).
"""
import argparse
import csv
import shutil
import subprocess
import sys
from pathlib import Path


def paginas(pdf: Path) -> int:
    saida = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    for linha in saida.splitlines():
        if linha.startswith("Pages:"):
            return int(linha.split()[1])
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--origem", default="PLDO 2027", help="pasta com os PDFs (padrão: 'PLDO 2027')")
    ap.add_argument("--destino", default="texto", help="pasta de saída (padrão: texto)")
    args = ap.parse_args()

    for prog in ("pdftotext", "pdfinfo"):
        if shutil.which(prog) is None:
            sys.exit(f"Erro: '{prog}' não encontrado. Instale o poppler-utils "
                     "(apt install poppler-utils / brew install poppler).")

    origem, destino = Path(args.origem), Path(args.destino)
    if not origem.is_dir():
        sys.exit(f"Erro: pasta de origem '{origem}' não existe.")

    linhas = []
    for pdf in sorted(origem.rglob("*.pdf")):
        rel = pdf.relative_to(origem)
        txt = destino / rel.with_suffix(".txt")
        txt.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["pdftotext", "-q", "-layout", str(pdf), str(txt)], check=True)
        n_pag = paginas(pdf)
        n_pal = len(txt.read_text(encoding="utf-8", errors="replace").split())
        # Menos de 2 palavras por página indica PDF digitalizado (imagem).
        aviso = "sem texto: precisa de OCR" if n_pal < 2 * max(n_pag, 1) else ""
        linhas.append([str(rel), n_pag, pdf.stat().st_size // 1024, n_pal, aviso])
        print(f"{n_pag:5d} pág  {n_pal:8d} palavras  {rel}" + (f"  [{aviso}]" if aviso else ""))

    destino.mkdir(parents=True, exist_ok=True)
    with open(destino / "inventario.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["arquivo", "paginas", "tamanho_kb", "palavras", "aviso"])
        w.writerows(linhas)
    print(f"\n{len(linhas)} PDFs processados. Inventário em {destino / 'inventario.csv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
