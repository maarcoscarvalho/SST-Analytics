
import pandas as pd

from src.indicadores import (
    indicadores_acidentes,
    indicadores_epis,
    indicadores_treinamentos,
)

from src.leitura_dados import (
    PROJETO_RAIZ,
    carregar_bases,
    localizar_planilha,
)

from src.relatorios import exportar_relatorio_pendencias

from src.tratamento_dados import (
    preparar_funcionarios,
    tratar_epis,
    tratar_treinamentos,
)

from src.visualizacoes import (
    mostrar_grafico_ocorrencias_tipo,
    mostrar_grafico_ocorrencias_setor,
    mostrar_grafico_epis_por_tipo,
    mostrar_grafico_epis_por_setor,
    mostrar_grafico_treinamentos_por_tipo,
    mostrar_grafico_troca_epis,
    mostrar_grafico_validade,
)


# ==========================================
# 1. LEITURA DAS BASES DE DADOS
# ==========================================

arquivo = localizar_planilha()
bases = carregar_bases(arquivo)


# ==========================================
# 2. TRATAMENTO DOS DADOS
# ==========================================

funcionarios = preparar_funcionarios(bases["funcionarios"])
treinamentos = tratar_treinamentos(bases["treinamentos"])
epis = tratar_epis(bases["epis"])


# ==========================================
# 3. INDICADORES DE TREINAMENTOS
# ==========================================

indicadores_treino = indicadores_treinamentos(treinamentos)

print("\nBASE DE TREINAMENTOS")
print(bases["treinamentos"].head())

print("\nTIPOS DE TREINAMENTOS")
print(indicadores_treino["tipos"])

print("\nSTATUS DOS TREINAMENTOS")
print(indicadores_treino["status"])

print("\nCARGA HORÁRIA TOTAL")
print(indicadores_treino["carga_horaria"])

print("\nCOMPARAÇÃO ENTRE STATUS E VALIDADE")
print(indicadores_treino["comparacao_status_validade"])

print("\nINDICADOR DE ATENÇÃO - TREINAMENTOS")
print(
    f"Treinamentos que precisam de atenção: "
    f"{indicadores_treino['total_atencao']}"
)

print(
    f"Percentual de atenção: "
    f"{indicadores_treino['percentual_atencao']:.2f}%"
)


# ==========================================
# 4. RELATÓRIO DE PENDÊNCIAS
# ==========================================

funcionarios_completos = funcionarios

treinamentos_com_funcionarios = treinamentos.merge(
    funcionarios_completos[
        ["MATRICULA", "NOME", "SETOR"]
    ].drop_duplicates("MATRICULA"),
    on="MATRICULA",
    how="left",
)

relatorio_pendencias = treinamentos_com_funcionarios[
    treinamentos_com_funcionarios["SITUACAO_VALIDADE"].isin([
        "Treinamento vencido",
        "Vence nos próximos 30 dias",
    ])
][
    [
        "MATRICULA",
        "NOME",
        "SETOR",
        "TREINAMENTO",
        "VALIDADE",
        "SITUACAO_VALIDADE",
    ]
]

relatorio_pendencias = relatorio_pendencias.sort_values(
    ["SETOR", "NOME"]
)

print("\nRELATÓRIO DE PENDÊNCIAS DE TREINAMENTOS")
print(relatorio_pendencias.to_string(index=False))

print("\nFUNCIONÁRIOS COM PENDÊNCIAS")
print(relatorio_pendencias["MATRICULA"].nunique())


# ==========================================
# 5. RESUMO DOS TREINAMENTOS
# ==========================================

resumo_treinamentos = (
    indicadores_treino["resumo_validade"]
    .rename_axis("SITUACAO")
    .reset_index(name="QUANTIDADE")
)

resumo_treinamentos = pd.concat(
    [
        resumo_treinamentos,
        pd.DataFrame([
            {
                "SITUACAO": "TOTAL DE TREINAMENTOS",
                "QUANTIDADE": len(treinamentos),
            },
            {
                "SITUACAO": "PRECISAM DE ATENÇÃO (%)",
                "QUANTIDADE": round(
                    indicadores_treino["percentual_atencao"], 2
                ),
            },
        ]),
    ],
    ignore_index=True,
)


# ==========================================
# 6. EXPORTAÇÃO DO RELATÓRIO
# ==========================================

relatorio_saida = (
    PROJETO_RAIZ
    / "relatorios"
    / "Relatorio_Pendencias_SST.xlsx"
)

exportar_relatorio_pendencias(
    relatorio_pendencias,
    resumo_treinamentos,
    relatorio_saida,
)

print("\nRELATÓRIO FORMATADO E SALVO COM SUCESSO!")
print(relatorio_saida)


# ==========================================
# 7. INDICADORES DE EPIs
# ==========================================

indicadores_epi = indicadores_epis(epis, funcionarios)

print("\nINDICADORES DE ENTREGA DE EPIs")

print(
    "Total de registros de entrega:",
    indicadores_epi["total_entregas"],
)

print(
    "Total de equipamentos entregues:",
    indicadores_epi["total_equipamentos"],
)

print("\nQUANTIDADE DE EPIs POR TIPO")
print(indicadores_epi["epis_por_tipo"])

print("\nQUANTIDADE DE EPIs POR SETOR")
print(indicadores_epi["epis_por_setor"])


# ==========================================
# 8. INDICADORES DE ACIDENTES
# ==========================================

indicadores_acidente = indicadores_acidentes(
    bases["acidentes"],
    funcionarios,
)

print("\nINDICADOR DE OCORRÊNCIAS POR SETOR")
print(indicadores_acidente["ocorrencias_setor"])


# ==========================================
# 9. VISUALIZAÇÃO DOS GRÁFICOS
# ==========================================

mostrar_grafico_validade(
    indicadores_treino["resumo_validade"]
)

mostrar_grafico_treinamentos_por_tipo(
    indicadores_treino["tipos"]
)

mostrar_grafico_troca_epis(
    epis["SITUACAO_TROCA"].value_counts()
)

mostrar_grafico_epis_por_setor(
    indicadores_epi["epis_por_setor"]
)

mostrar_grafico_epis_por_tipo(
    indicadores_epi["epis_por_tipo"]
)

mostrar_grafico_ocorrencias_tipo(
    indicadores_acidente["ocorrencias_tipo"]
)

mostrar_grafico_ocorrencias_setor(
    indicadores_acidente["ocorrencias_setor"]
)

