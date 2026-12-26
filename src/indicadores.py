import pandas as pd


def indicadores_treinamentos(treinamentos: pd.DataFrame) -> dict:
    resumo_validade = (
        treinamentos["SITUACAO_VALIDADE"]
        .value_counts()
        .reindex([
            "Treinamento vencido",
            "Vence nos próximos 30 dias",
            "Dentro da validade",
        ], fill_value=0)
    )

    treinamentos_atencao = treinamentos[
        treinamentos["SITUACAO_VALIDADE"].isin([
            "Treinamento vencido",
            "Vence nos próximos 30 dias",
        ])
    ]

    return {
        "tipos": treinamentos["TREINAMENTO"].value_counts(),
        "status": treinamentos["STATUS"].value_counts(),
        "carga_horaria": int(treinamentos["CARGA_HORARIA"].sum()),
        "comparacao_status_validade": pd.crosstab(
            treinamentos["STATUS"],
            treinamentos["SITUACAO_VALIDADE"],
        ),
        "resumo_validade": resumo_validade,
        "treinamentos_atencao": treinamentos_atencao,
        "total_atencao": len(treinamentos_atencao),
        "percentual_atencao": (
            len(treinamentos_atencao) / len(treinamentos) * 100
            if len(treinamentos) > 0
            else 0
        ),
    }


def indicadores_epis(
    epis: pd.DataFrame,
    funcionarios: pd.DataFrame,
) -> dict:
    dados_funcionarios = (
        funcionarios[["MATRICULA", "SETOR"]]
        .drop_duplicates(subset="MATRICULA")
        .rename(columns={"SETOR": "SETOR_FUNCIONARIO"})
    )

    epis_com_setor = epis.merge(
        dados_funcionarios,
        on="MATRICULA",
        how="left",
    )

    epis_por_tipo = (
        epis.groupby("EPI")["QUANTIDADE"]
        .sum()
        .reset_index()
        .sort_values("QUANTIDADE", ascending=False)
    )

    epis_por_setor = (
        epis_com_setor.groupby("SETOR_FUNCIONARIO")["QUANTIDADE"]
        .sum()
        .reset_index()
        .sort_values("QUANTIDADE", ascending=False)
    )

    return {
        "total_entregas": len(epis),
        "total_equipamentos": int(epis["QUANTIDADE"].sum()),
        "epis_por_tipo": epis_por_tipo,
        "epis_por_setor": epis_por_setor,
        "epis_com_setor": epis_com_setor,
    }


def indicadores_acidentes(
    acidentes: pd.DataFrame,
    funcionarios: pd.DataFrame,
) -> dict:
    dados_funcionarios = (
        funcionarios[["MATRICULA", "SETOR"]]
        .drop_duplicates(subset="MATRICULA")
        .rename(columns={"SETOR": "SETOR_FUNCIONARIO"})
    )

    base = acidentes.merge(dados_funcionarios, on="MATRICULA", how="left")

    ocorrencias_tipo = (
        acidentes.groupby("TIPO")
        .size()
        .reset_index(name="QUANTIDADE")
    )

    ocorrencias_setor = (
        base.groupby("SETOR_FUNCIONARIO")
        .size()
        .reset_index(name="QUANTIDADE")
    )

    total = ocorrencias_setor["QUANTIDADE"].sum()
    ocorrencias_setor["PERCENTUAL"] = (
        ocorrencias_setor["QUANTIDADE"] / total * 100
        if total > 0
        else 0
    )

    return {
        "ocorrencias_tipo": ocorrencias_tipo,
        "ocorrencias_setor": ocorrencias_setor,
    }
