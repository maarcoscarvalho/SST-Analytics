import pandas as pd
from pathlib import Path

# Localizando a planilha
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

# Importando funcionários
funcionarios = pd.read_excel(
    arquivo,
    sheet_name="FUNCIONARIOS"
)

# Convertendo texto para data
funcionarios["DATA_ADMISSAO"] = pd.to_datetime(
    funcionarios["DATA_ADMISSAO"]
)

# Criando uma coluna com o ano de admissão
funcionarios["ANO_ADMISSAO"] = (
    funcionarios["DATA_ADMISSAO"].dt.year
)

# Exibindo os resultados
print("\n--- DADOS TRATADOS ---")
print(funcionarios.head())

print("\n--- TIPOS DE DADOS ATUALIZADOS ---")
print(funcionarios.dtypes)

print("\n--- FUNCIONÁRIOS POR ANO DE ADMISSÃO ---")
print(funcionarios["ANO_ADMISSAO"].value_counts().sort_index())