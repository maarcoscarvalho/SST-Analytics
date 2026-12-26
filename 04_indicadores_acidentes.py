import pandas as pd
from pathlib import Path

# 1. Localizando a planilha
nome_arquivo = "SST_Analytics_Base_Ficticia.xlsx"

pastas = [Path.cwd(), *Path.cwd().parents]

candidatos = [
    caminho
    for pasta in pastas
    for caminho in (
        pasta / "dados" / nome_arquivo,
        pasta / nome_arquivo
    )
]

arquivo = next(
    (caminho.resolve() for caminho in candidatos if caminho.is_file()),
    None
)

if arquivo is None:
    raise FileNotFoundError(f"Não foi possível localizar {nome_arquivo}")

# 2. Importando as bases
funcionarios = pd.read_excel(
    arquivo,
    sheet_name="FUNCIONARIOS"
)

acidentes = pd.read_excel(
    arquivo,
    sheet_name="ACIDENTES"
)

# 3. Conferindo as colunas
print("\n--- COLUNAS DE ACIDENTES ---")
print(acidentes.columns.tolist())

print("\n--- COLUNAS DE FUNCIONÁRIOS ---")
print(funcionarios.columns.tolist())

# 4. Preparando os dados dos funcionários
dados_funcionarios = funcionarios[
    ["MATRICULA", "SETOR"]
].drop_duplicates(subset="MATRICULA")

# 5. Cruzando as tabelas
base = acidentes.merge(
    dados_funcionarios,
    on="MATRICULA",
    how="left",
    suffixes=("_ACIDENTE", "_FUNCIONARIO")
)

# 6. Conferindo o cruzamento
print("\n--- DADOS CRUZADOS ---")
print(base.head())

# 7. Criando o indicador
ocorrencias_setor = (
    base.groupby("SETOR_FUNCIONARIO")
    .size()
    .reset_index(name="QUANTIDADE_OCORRENCIAS")
)

# 8. Exibindo o resultado
print("\n--- OCORRÊNCIAS POR SETOR ---")
print(ocorrencias_setor)

print("\nTOTAL DE OCORRÊNCIAS:")
print(len(acidentes))

# 9. Analisando ocorrências por tipo
ocorrencias_tipo = (
    acidentes.groupby("TIPO")
    .size()
    .reset_index(name="QUANTIDADE")
    .sort_values(
        by="QUANTIDADE",
        ascending=False
    )
)

print("\n--- OCORRÊNCIAS POR TIPO ---")
print(ocorrencias_tipo)

# 10. Analisando status das ações
status_acoes = (
    acidentes.groupby("STATUS_ACAO")
    .size()
    .reset_index(name="QUANTIDADE")
)

print("\n--- STATUS DAS AÇÕES ---")
print(status_acoes)