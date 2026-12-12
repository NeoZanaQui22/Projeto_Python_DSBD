# S&M Business Analytics

Dashboard interativo desenvolvido com Streamlit para análise de dados de monitoramento de máquinas.

## Funcionalidades

- Importação de arquivos CSV ou Excel
- Visualização dos registros carregados
- Agrupamento de máquinas com K-Means
- Identificação de valores fora do padrão com Isolation Forest
- Gráficos interativos com Plotly
- Temas claro e escuro
- Interface responsiva

## Gráficos disponíveis

- Distribuição das máquinas por status
- Produção total por turno
- Quantidade de máquinas por turno e status
- Relação entre vibração e temperatura por status
- Relação entre vibração e temperatura por cluster
- Máquinas defeituosas e não defeituosas por cluster

## Tecnologias

- Python
- Streamlit
- Pandas
- Plotly Express
- Scikit-learn

## Instalação

1. Clone o repositório:

```bash
git clone https://github.com/NeoZanaQui22/Projeto_Python_DSBD.git
cd Projeto_Python_DSBD
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução

```bash
streamlit run app.py
```

Acesse o endereço informado pelo Streamlit no navegador.

## Uso

1. Selecione o número de clusters no painel lateral.
2. Escolha o tema claro ou escuro.
3. Envie um arquivo CSV ou Excel.
4. Navegue entre KPIs, Registros e Agrupamentos.

## Estrutura do projeto

```text
Projeto_Python_DSBD/
├── app.py
├── logo.png
├── README.md
└── requirements.txt
```
