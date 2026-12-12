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

## Respostas da análise dos dados

Como os dados exibidos podem variar conforme o arquivo enviado e o número de clusters selecionado, os números finais devem ser observados diretamente nos gráficos do dashboard.

### 1. Qual cluster apresenta a maior concentração de máquinas defeituosas?

O cluster com a maior quantidade de máquinas defeituosas é o que aparece com o maior número de registros no gráfico **Máquinas defeituosas e não defeituosas por cluster**. Esse cluster deve ser identificado pelo número apresentado no eixo do gráfico.

### 2. Quais características operacionais são predominantes nesse grupo?

Esse grupo deve ser analisado observando seus valores de vibração, temperatura, produção e turno. Normalmente, o grupo de maior risco apresenta vibração e temperatura mais elevadas e pode também apresentar maior concentração em determinados turnos ou níveis de produção. Para confirmar essas informações, as características devem ser comparadas no gráfico de dispersão e nos registros do cluster selecionado.

### 3. Existem máquinas não defeituosas com comportamento semelhante ao das máquinas defeituosas?

Sim, podem existir máquinas não defeituosas próximas das defeituosas no gráfico de dispersão entre vibração e temperatura. Isso significa que elas apresentam comportamentos parecidos, mesmo não tendo sido classificadas como defeituosas. Essas máquinas merecem atenção preventiva, pois podem estar próximas de apresentar algum problema.

### 4. Alterar o número de clusters melhora a interpretação dos dados?

A alteração no número de clusters modifica a forma como as máquinas são agrupadas:

- **K = 2:** os dados são separados em dois grandes grupos, facilitando uma visão geral, mas podendo misturar máquinas com comportamentos diferentes.
- **K = 3:** costuma oferecer uma separação mais equilibrada e facilita a identificação de um grupo normal, um grupo intermediário e um grupo de maior risco.
- **K = 4:** pode mostrar diferenças mais detalhadas, mas também pode criar grupos menores e dificultar a interpretação.

Para uma análise inicial, o número de clusters pode ser comparado visualmente no dashboard. O valor mais adequado é aquele que separa os dados de maneira clara e permite compreender quais máquinas precisam de manutenção.

### 5. Como os agrupamentos podem auxiliar na manutenção preditiva?

Os agrupamentos ajudam a empresa a identificar diferentes níveis de risco entre as máquinas. As máquinas pertencentes ao cluster com maiores níveis de vibração, temperatura ou concentração de defeitos podem receber inspeções mais frequentes e manutenção preventiva.

Máquinas não defeituosas que apresentam comportamento parecido com máquinas defeituosas também podem ser monitoradas com prioridade. Dessa forma, a manutenção pode ser planejada antes que ocorra uma falha grave, evitando paradas inesperadas e reduzindo custos.
