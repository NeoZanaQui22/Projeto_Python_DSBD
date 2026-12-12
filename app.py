# Importar biblioteca

import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.cluster import KMeans
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

# Definir paleta de cores institucional S&M Analytics
CORES = {
    "primaria_escura": "#0F172A",  # Navy
    "destaque_azul": "#0284C7",    # Cyan / Electric Blue
    "destaque_teal": "#0D9488",    # Teal / Emerald
    "texto_secundario": "#64748B", # Gray
    "fundo_card": "#F1F5F9",       # Light Gray
    "branco": "#000000"
}

st.set_page_config(
    page_title='S&M Business Analytics',
    page_icon='📊',
    layout='wide'
)

st.markdown("""
<style>
    .stApp {
        background-color: #F1F5F9;
    }

    [data-testid="stHeader"] {
        background-color: #F1F5F9;
    }

    [data-testid="stSidebar"] {
        background-color: #0F172A;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF;
    }

    [data-testid="stSidebar"] hr {
        border-color: #CBD5E1;
        opacity: 0.7;
    }

    [data-testid="stSidebar"] [data-baseweb="input"],
    [data-testid="stSidebar"] [data-baseweb="select"],
    [data-testid="stSidebar"] [data-baseweb="slider"] {
        background-color: #FFFFFF;
        border-radius: 8px;
    }

    [data-testid="stSidebar"] [data-baseweb="input"] *,
    [data-testid="stSidebar"] [data-baseweb="select"] *,
    [data-testid="stSidebar"] [data-baseweb="slider"] * {
        color: #0F172A;
    }

    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: #FFFFFF;
    }

    [data-testid="stSidebar"] .stButton > button {
        background-color: #0284C7;
        color: #FFFFFF;
        border: 1px solid #0284C7;
        border-radius: 8px;
        font-weight: 600;
    }

    [data-testid="stSidebar"] .stButton > button:hover {
        background-color: #0D9488;
        border-color: #0D9488;
        color: #FFFFFF;
    }

    h1, h2, h3 {
        color: #000000;
    }

    [data-testid="stPlotlyChart"] {
        background-color: #000000;
        border: 1px solid #64748B;
        border-radius: 10px;
        padding: 8px;
        margin-bottom: 16px;
    }

    [data-testid="stDataFrame"] {
        background-color: #000000;
        border-radius: 10px;
    }

    .cabecalho-preto {
        color: #000000;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='cabecalho-adaptavel'>Análise de dados</h1>", unsafe_allow_html=True)

st.markdown("<h2 class='cabecalho-adaptavel'>Relatório de Monitoramento de Máquinas</h2>", unsafe_allow_html=True)

st.markdown("<h3 class='cabecalho-adaptavel'>Resumo dos dados carregados</h3>", unsafe_allow_html=True)

if "df_base" not in st.session_state:
    st.session_state.df_base = None
if "nome_arquivo" not in st.session_state:
    st.session_state.nome_arquivo = None
if "tela" not in st.session_state:
    st.session_state.tela = "kpi"
if "tema" not in st.session_state:
    st.session_state.tema = "Claro"

# Tela de Boas-vindas
st.divider()


# Barra lateral
with st.sidebar:
    st.image("logo.png", width=130)
    
    st.write("---")
    st.write("Navegação")

    arquivo = st.file_uploader("Envie um CSV ou Excel", type=["csv", "xlsx"])
    if arquivo is not None:
        st.session_state.nome_arquivo = arquivo.name
        if arquivo.name.lower().endswith(".csv"):
            st.session_state.df_base = pd.read_csv(arquivo)
        else:
            st.session_state.df_base = pd.read_excel(arquivo)

    if st.session_state.nome_arquivo:
        st.write(f"Arquivo carregado: **{st.session_state.nome_arquivo}**")

    k = st.slider("Quantos grupos (K-Means)?", 2, 6, 3)

    if st.button("KPIs", use_container_width=True):
        st.session_state.tela = "kpi"
    if st.button("Registros", use_container_width=True):
        st.session_state.tela = "registros"
    if st.button("Agrupamentos", use_container_width=True):
        st.session_state.tela = "Agrupamentos"

    tema_selecionado = st.radio(
        "Tema",
        ["Claro", "Escuro"],
        horizontal=True,
        key="tema"
    )

# Estilo CSS dinâmico para temas claro e escuro
if st.session_state.tema == "Escuro":
    fundo = "#0F172A"
    fundo_secundario = "#111827"
    texto = "#FFFFFF"
    texto_secundario = "#CBD5E1"
    borda = "#334155"
    sidebar_fundo = "#020617"
    sidebar_texto = "#FFFFFF"
    sidebar_texto_secundario = "#CBD5E1"
    campo_fundo = "#1E293B"
    campo_texto = "#FFFFFF"
else:
    fundo = "#FFFFFF"
    fundo_secundario = "#F1F5F9"
    texto = "#000000"
    texto_secundario = "#475569"
    borda = "#CBD5E1"
    sidebar_fundo = "#FFFFFF"
    sidebar_texto = "#0F172A"
    sidebar_texto_secundario = "#475569"
    campo_fundo = "#F8FAFC"
    campo_texto = "#0F172A"

CORES["branco"] = fundo

def estilizar_grafico(fig):
    fig.update_layout(
        plot_bgcolor=fundo,
        paper_bgcolor=fundo,
        font={"color": texto},
        title={"text": fig.layout.title.text if fig.layout.title else None, "font": {"color": texto}},
        legend={"font": {"color": texto}, "title": {"font": {"color": texto}}},
        xaxis={"title_font": {"color": texto}, "tickfont": {"color": texto}, "gridcolor": borda},
        yaxis={"title_font": {"color": texto}, "tickfont": {"color": texto}, "gridcolor": borda}
    )
    return fig

st.markdown(f"""
<style>
    .stApp {{
        background-color: {fundo_secundario};
        color: {texto};
    }}

    [data-testid="stHeader"] {{
        background-color: {fundo_secundario};
    }}

    [data-testid="stToolbar"] {{
        color: {texto};
    }}

    [data-testid="stSidebar"] {{
        background-color: {sidebar_fundo};
        border-right: 1px solid {borda};
    }}

    [data-testid="stSidebar"] * {{
        color: {sidebar_texto};
    }}

    [data-testid="stSidebar"] hr {{
        border-color: {borda};
        opacity: 0.7;
    }}

    [data-testid="stSidebar"] [data-baseweb="input"],
    [data-testid="stSidebar"] [data-baseweb="select"],
    [data-testid="stSidebar"] [data-baseweb="slider"] {{
        background-color: {campo_fundo};
        border-radius: 8px;
    }}

    [data-testid="stSidebar"] [data-baseweb="input"] *,
    [data-testid="stSidebar"] [data-baseweb="select"] *,
    [data-testid="stSidebar"] [data-baseweb="slider"] * {{
        color: {campo_texto};
    }}

    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {{
        color: {sidebar_texto_secundario};
    }}

    [data-testid="stSidebar"] .stButton > button {{
        background-color: {CORES['destaque_azul']};
        color: #FFFFFF;
        border: 1px solid {CORES['destaque_azul']};
        border-radius: 8px;
        font-weight: 600;
    }}

    [data-testid="stSidebar"] .stButton > button:hover {{
        background-color: {CORES['destaque_teal']};
        border-color: {CORES['destaque_teal']};
    }}

    h1, h2, h3, h4, p, span, label, [data-testid="stMarkdownContainer"] {{
        color: {texto} !important;
    }}

    [data-testid="stPlotlyChart"] {{
        background-color: {fundo};
        border: 1px solid {borda};
        border-radius: 10px;
        padding: 8px;
        margin-bottom: 16px;
    }}

    [data-testid="stDataFrame"] {{
        background-color: {fundo};
        color: {texto};
        border: 1px solid {borda};
        border-radius: 10px;
    }}

    [data-testid="stMetric"] {{
        background-color: {fundo};
        color: {texto};
        border: 1px solid {borda};
        border-radius: 10px;
        padding: 12px;
    }}

    [data-testid="stFileUploader"] {{
        background-color: {campo_fundo};
        border: 1px solid {borda};
        border-radius: 10px;
        padding: 10px;
    }}

    [data-testid="stFileUploader"] * {{
        color: {campo_texto} !important;
    }}

    [data-testid="stFileUploader"] section {{
        background-color: {campo_fundo};
        border: 1px dashed {borda};
        border-radius: 8px;
    }}

    [data-testid="stFileUploader"] button {{
        background-color: {CORES['destaque_azul']} !important;
        color: #FFFFFF !important;
        border: 1px solid {CORES['destaque_azul']} !important;
        border-radius: 8px;
    }}

    .cabecalho-adaptavel {{
        color: {texto} !important;
    }}

    [data-testid="stAlert"] {{
        background-color: {fundo};
        color: {texto};
        border: 1px solid {borda};
    }}

    [data-testid="stAlert"] * {{
        color: {texto} !important;
    }}

    [data-testid="stTextInput"] input,
    [data-testid="stSelectbox"] div,
    [data-testid="stMultiSelect"] div {{
        background-color: {campo_fundo};
        color: {campo_texto};
        border-color: {borda};
    }}

    [data-testid="stDataFrame"] [role="columnheader"],
    [data-testid="stDataFrame"] [role="gridcell"] {{
        background-color: {fundo} !important;
        color: {texto} !important;
        border-color: {borda} !important;
    }}

    [data-testid="stCaptionContainer"] {{
        color: {texto_secundario} !important;
    }}

    div[data-testid="stMarkdownContainer"] {{
        color: {texto};
    }}

    .stSelectbox, .stRadio, .stSlider {{
        color: {texto};
    }}
</style>
""", unsafe_allow_html=True)

# Título da Página
st.markdown(
    f"# <span class='cabecalho-adaptavel'>Dashboard S&M Analytics</span>",
    unsafe_allow_html=True
)

if st.session_state.df_base is None:
    st.write("Envie um arquivo na barra à esquerda.")
    st.stop()

# 3. Cópia limpa para recalcular sem acumular colunas
df = st.session_state.df_base.copy()

colunas = df.select_dtypes("number").columns.tolist()
if len(colunas) < 2:
    st.write("O arquivo precisa ter pelo menos 2 colunas com números.")
    st.stop()

# 4. Cálculos de Machine Learning
dados = df[colunas].fillna(0)
dados_escala = StandardScaler().fit_transform(dados)

df["grupo"] = KMeans(n_clusters=k, random_state=42).fit_predict(dados_escala)
df["fora_do_padrao"] = IsolationForest(contamination=0.05, random_state=42).fit_predict(dados_escala)

# 5. Saída logo abaixo do st.write principal, conforme o botão clicado
if st.session_state.tela == "registros":
    st.dataframe(df)

elif st.session_state.tela == "kpi":
    # Localiza as colunas mesmo com variações simples de acentos ou nomes em inglês
    def localizar_coluna(palavras):
        for coluna in df.columns:
            nome = str(coluna).strip().lower()
            nome = nome.replace("ã", "a").replace("á", "a").replace("à", "a")
            nome = nome.replace("õ", "o").replace("ó", "o").replace("é", "e").replace("ê", "e")
            nome = nome.replace("í", "i").replace("ç", "c")
            if any(palavra in nome for palavra in palavras):
                return coluna
        return None

    status_col = localizar_coluna(["status"])
    turno_col = localizar_coluna(["turno", "shift"])
    producao_col = localizar_coluna(["producao", "produção", "production", "output"])
    vibracao_col = localizar_coluna(["vibracao", "vibração", "vibration"])
    temperatura_col = localizar_coluna(["temperatura", "temperature"])
    defeito_col = localizar_coluna(["defeito", "defeituosa", "defect", "fault"])

    if status_col:
        fig = px.pie(
            df,
            names=status_col,
            title="Distribuição das máquinas por status",
            color_discrete_sequence=[CORES["destaque_azul"], CORES["destaque_teal"], CORES["primaria_escura"]]
        )
        fig = estilizar_grafico(fig)
        st.plotly_chart(fig, use_container_width=True)

    if turno_col and producao_col:
        producao_turno = df.groupby(turno_col, as_index=False)[producao_col].sum()
        fig = px.bar(
            producao_turno,
            x=turno_col,
            y=producao_col,
            title="Produção total por turno",
            labels={turno_col: "Turno", producao_col: "Produção"},
            color_discrete_sequence=[CORES["destaque_azul"]]
        )
        fig = estilizar_grafico(fig)
        st.plotly_chart(fig, use_container_width=True)

    if turno_col and status_col:
        maquinas_turno_status = df.groupby([turno_col, status_col], as_index=False).size()
        fig = px.bar(
            maquinas_turno_status,
            x=turno_col,
            y="size",
            color=status_col,
            barmode="group",
            title="Quantidade de máquinas por turno e status",
            labels={"size": "Quantidade de máquinas", turno_col: "Turno", status_col: "Status"},
            color_discrete_sequence=[CORES["destaque_azul"], CORES["destaque_teal"], CORES["primaria_escura"]]
        )
        fig = estilizar_grafico(fig)
        st.plotly_chart(fig, use_container_width=True)

    if vibracao_col and temperatura_col and status_col:
        fig = px.scatter(
            df,
            x=vibracao_col,
            y=temperatura_col,
            color=status_col,
            title="Relação entre vibração e temperatura por status",
            labels={vibracao_col: "Vibração", temperatura_col: "Temperatura", status_col: "Status"},
            color_discrete_sequence=[CORES["destaque_azul"], CORES["destaque_teal"], CORES["primaria_escura"]]
        )
        fig = estilizar_grafico(fig)
        st.plotly_chart(fig, use_container_width=True)

    if vibracao_col and temperatura_col:
        fig = px.scatter(
            df,
            x=vibracao_col,
            y=temperatura_col,
            color="grupo",
            title="Relação entre vibração e temperatura por cluster",
            labels={vibracao_col: "Vibração", temperatura_col: "Temperatura", "grupo": "Cluster"},
            color_discrete_sequence=[CORES["destaque_azul"], CORES["destaque_teal"], CORES["primaria_escura"]]
        )
        fig = estilizar_grafico(fig)
        st.plotly_chart(fig, use_container_width=True)

    if defeito_col:
        defeitos_cluster = df.groupby(["grupo", defeito_col], as_index=False).size()
        fig = px.bar(
            defeitos_cluster,
            x="grupo",
            y="size",
            color=defeito_col,
            barmode="group",
            title="Máquinas defeituosas e não defeituosas por cluster",
            labels={"size": "Quantidade de máquinas", "grupo": "Cluster", defeito_col: "Defeito"},
            color_discrete_sequence=[CORES["destaque_azul"], CORES["destaque_teal"]]
        )
        fig = estilizar_grafico(fig)
        st.plotly_chart(fig, use_container_width=True)

    ausentes = [
        nome for nome, coluna in {
            "status": status_col,
            "turno": turno_col,
            "produção": producao_col,
            "vibração": vibracao_col,
            "temperatura": temperatura_col,
            "defeito/defeituosa": defeito_col
        }.items() if coluna is None
    ]
    if ausentes:
        st.info("Colunas não identificadas: " + ", ".join(ausentes) + ". Renomeie essas informações no arquivo para gerar todos os gráficos.")

elif st.session_state.tela == "Agrupamentos":
    agrupamento_selecionado = st.selectbox("Selecione o agrupamento", sorted(df["grupo"].unique()))
    st.write(f"Registros do grupo {agrupamento_selecionado}:")
    st.dataframe(df[df["grupo"] == agrupamento_selecionado])


