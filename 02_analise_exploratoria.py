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

# 1. Visualizando os primeiros registros
print("\n--- PRIMEIROS FUNCIONÁRIOS ---")
print(funcionarios.head())

# 2. Conhecendo as colunas
print("\n--- COLUNAS DA BASE ---")
print(funcionarios.columns.tolist())

# 3. Conhecendo os tipos de dados
print("\n--- TIPOS DE DADOS ---")
print(funcionarios.dtypes)

# 4. Verificando campos vazios
print("\n--- CAMPOS VAZIOS ---")
print(funcionarios.isnull().sum())

# 5. Quantidade de funcionários por setor
print("\n--- FUNCIONÁRIOS POR SETOR ---")
print(funcionarios["SETOR"].value_counts())
