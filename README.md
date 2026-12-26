##SST Analytics

Projeto autoral de análise de dados aplicado à Segurança e Saúde do Trabalho (SST), desenvolvido com Python.

O objetivo é transformar dados de acidentes, entrega de Equipamentos de Proteção Individual (EPIs) e treinamentos em indicadores e relatórios que auxiliem no acompanhamento da gestão de SST.

#Funcionalidades

Leitura de dados de planilhas Excel.

Tratamento e organização dos dados com Pandas.

Análise de validade de treinamentos.

Identificação de treinamentos vencidos e próximos do vencimento.

Análise de entrega de EPIs por tipo e setor.

Análise de ocorrências por tipo e setor.

Geração de gráficos com Matplotlib.

Exportação de relatórios formatados em Excel.

#Tecnologias utilizadas

Python

Pandas

Matplotlib

OpenPyXL

##Estrutura do projeto

├── dados/
│   └── SST_Analytics_Base_Ficticia.xlsx
├── src/
│   ├── __init__.py
│   ├── leitura_dados.py
│   ├── tratamento_dados.py
│   ├── indicadores.py
│   ├── relatorios.py
│   └── visualizacoes.py
├── relatorios/
│   └── Relatorio_Pendencias_SST.xlsx
├── 02_analise_exploratoria.py
├── 03_tratamento_dados.py
├── 04_indicadores_acidentes.py
├── 05_visualizacao_dados.py
├── index.ipynb
├── requirements.txt
├── .gitignore
└── README.md

##Como executar

#1. Clone o repositório

git clone https://github.com/maarcoscarvalho/SST-Analytics.git

#2. Acesse a pasta do projeto

cd SST-Analytics

#3. Crie um ambiente virtual

python3 -m venv .venv

#4. Ative o ambiente virtual

No macOS ou Linux:

source .venv/bin/activate

#5. Instale as dependências

pip install -r requirements.txt

#6. Execute o projeto

python 05_visualizacao_dados.py

##Dados

O projeto utiliza uma base de dados fictícia, criada exclusivamente para fins educacionais e de demonstração.

Os dados não representam registros reais de funcionários, acidentes ou treinamentos.

#Autor

Desenvolvido como projeto autoral de aprendizado e aplicação prática de Python na análise de dados de Segurança do Trabalho.