from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter


def exportar_relatorio_pendencias(
    relatorio_pendencias: pd.DataFrame,
    resumo_treinamentos: pd.DataFrame,
    caminho_saida: Path,
) -> Path:
    caminho_saida.parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(caminho_saida, engine="openpyxl") as writer:
        relatorio_pendencias.to_excel(
            writer,
            sheet_name="PENDENCIAS",
            index=False,
        )
        resumo_treinamentos.to_excel(
            writer,
            sheet_name="RESUMO",
            index=False,
        )

    workbook = load_workbook(caminho_saida)

    for nome_aba in ("PENDENCIAS", "RESUMO"):
        planilha = workbook[nome_aba]

        for celula in planilha[1]:
            celula.font = Font(bold=True, color="FFFFFF", size=11)
            celula.fill = PatternFill(fill_type="solid", fgColor="1F4E78")
            celula.alignment = Alignment(horizontal="center", vertical="center")
        if nome_aba == "RESUMO":
            planilha["B6"].number_format = '0.00"%"'
        if nome_aba == "PENDENCIAS":
            for linha in range(2, planilha.max_row + 1):
                situacao = planilha.cell(row=linha, column=6)
                if situacao.value == "Treinamento vencido":
                    situacao.fill = PatternFill(fill_type="solid", fgColor="F4CCCC")
                elif situacao.value == "Vence nos próximos 30 dias":
                    situacao.fill = PatternFill(fill_type="solid", fgColor="FCE4D6")

            for linha in range(2, planilha.max_row + 1):
                planilha.cell(row=linha, column=5).number_format = "DD/MM/YYYY"

        for coluna in planilha.columns:
            maior_comprimento = max(
                (len(str(celula.value)) for celula in coluna if celula.value is not None),
                default=0,
            )
            letra_coluna = get_column_letter(coluna[0].column)
            planilha.column_dimensions[letra_coluna].width = min(maior_comprimento + 3, 45)

        for linha in planilha.iter_rows(min_row=2):
            for celula in linha:
                celula.alignment = Alignment(vertical="center")

        planilha.row_dimensions[1].height = 25
        planilha.auto_filter.ref = planilha.dimensions
        planilha.freeze_panes = "A2"

    workbook.save(caminho_saida)
    return caminho_saida
