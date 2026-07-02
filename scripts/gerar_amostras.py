"""Gera as planilhas de exemplo em ../entrada.

Cada filial vira um arquivo .xlsx com o mesmo cabeçalho. O robô do PAD
consolida todos eles num relatório único. Rode uma vez:

    python scripts/gerar_amostras.py
"""
from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook

CABECALHO = ["Data", "Produto", "Categoria", "Quantidade", "ValorUnitario", "Total"]

FILIAIS = {
    "vendas_filial_norte": [
        ["2026-06-01", "Notebook", "Eletrônicos", 3, 3500.00],
        ["2026-06-02", "Mouse", "Acessórios", 20, 45.00],
        ["2026-06-03", "Teclado", "Acessórios", 12, 120.00],
        ["2026-06-05", "Monitor", "Eletrônicos", 5, 900.00],
    ],
    "vendas_filial_sul": [
        ["2026-06-01", "Cadeira", "Móveis", 8, 650.00],
        ["2026-06-02", "Mesa", "Móveis", 4, 1200.00],
        ["2026-06-04", "Notebook", "Eletrônicos", 2, 3500.00],
        ["2026-06-06", "Headset", "Acessórios", 15, 180.00],
    ],
    "vendas_filial_leste": [
        ["2026-06-02", "Monitor", "Eletrônicos", 7, 900.00],
        ["2026-06-03", "Cadeira", "Móveis", 10, 650.00],
        ["2026-06-05", "Mouse", "Acessórios", 30, 45.00],
        ["2026-06-07", "Webcam", "Acessórios", 9, 210.00],
    ],
}

DEST = Path(__file__).resolve().parent.parent / "entrada"


def gerar() -> None:
    DEST.mkdir(exist_ok=True)
    for nome, linhas in FILIAIS.items():
        wb = Workbook()
        ws = wb.active
        ws.title = "Vendas"
        ws.append(CABECALHO)
        for data, produto, categoria, qtd, unit in linhas:
            total = round(qtd * unit, 2)
            ws.append([data, produto, categoria, qtd, unit, total])
        caminho = DEST / f"{nome}.xlsx"
        wb.save(caminho)
        print(f"gerado: {caminho.name} ({len(linhas)} linhas)")


if __name__ == "__main__":
    gerar()
