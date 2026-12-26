import pandas as pd


def preparar_funcionarios(funcionarios: pd.DataFrame) -> pd.DataFrame:
    return (
        funcionarios[["MATRICULA", "NOME", "SETOR"]]
        .drop_duplicates(subset="MATRICULA")
    )


def classificar_validade(dias: float) -> str:
    if pd.isna(dias):
        return "Sem validade informada"
    if dias < 0:
        return "Treinamento vencido"
    if dias <= 30:
        return "Vence nos próximos 30 dias"
    return "Dentro da validade"


def classificar_troca(dias: float) -> str:
    if pd.isna(dias):
        return "Sem data prevista"
    if dias < 0:
        return "Data prevista ultrapassada"
    if dias <= 30:
        return "Troca nos próximos 30 dias"
    return "Dentro do prazo previsto"


def tratar_treinamentos(treinamentos: pd.DataFrame) -> pd.DataFrame:
    dados = treinamentos.copy()
    dados["DATA_REALIZACAO"] = pd.to_datetime(dados["DATA_REALIZACAO"])
    dados["VALIDADE"] = pd.to_datetime(dados["VALIDADE"])

    hoje = pd.Timestamp.today().normalize()
    dados["DIAS_PARA_VENCER"] = (dados["VALIDADE"] - hoje).dt.days
    dados["SITUACAO_VALIDADE"] = dados["DIAS_PARA_VENCER"].apply(classificar_validade)
    return dados


def tratar_epis(epis: pd.DataFrame) -> pd.DataFrame:
    dados = epis.copy()
    dados["DATA_TROCA_PREVISTA"] = pd.to_datetime(dados["DATA_TROCA_PREVISTA"])

    hoje = pd.Timestamp.today().normalize()
    dados["DIAS_PARA_TROCA"] = (dados["DATA_TROCA_PREVISTA"] - hoje).dt.days
    dados["SITUACAO_TROCA"] = dados["DIAS_PARA_TROCA"].apply(classificar_troca)
    return dados
