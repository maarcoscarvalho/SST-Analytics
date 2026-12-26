from pathlib import Path

import pandas as pd


PROJETO_RAIZ = Path(__file__).resolve().parents[1]
NOME_PLANILHA = "SST_Analytics_Base_Ficticia.xlsx"


def localizar_planilha(nome_arquivo: str = NOME_PLANILHA) -> Path:
    candidatos = (
        PROJETO_RAIZ / "dados" / nome_arquivo,
        PROJETO_RAIZ / nome_arquivo,
        Path.cwd() / "dados" / nome_arquivo,
        Path.cwd() / nome_arquivo,
    )

    for candidato in candidatos:
        if candidato.is_file():
            return candidato.resolve()

    raise FileNotFoundError(f"Não foi possível localizar {nome_arquivo}")


def carregar_bases(arquivo: Path) -> dict[str, pd.DataFrame]:
    return {
        "funcionarios": pd.read_excel(arquivo, sheet_name="FUNCIONARIOS"),
        "acidentes": pd.read_excel(arquivo, sheet_name="ACIDENTES"),
        "epis": pd.read_excel(arquivo, sheet_name="EPIS"),
        "treinamentos": pd.read_excel(arquivo, sheet_name="TREINAMENTOS"),
    }
