import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from scipy import stats

# Configuração de página(mostrar a tabela completa)
st.set_page_config(layout="wide")

# Lendo o arquivo
df_rh=pd.read_excel("./arquivos_analise/dados_rh_DSM_ADS.xlsx")

st.title("📊 Análise Estatística RH")

# Filtros
generos=st.sidebar.multiselect("Filtrar por Gênero", df_rh["Gênero"].unique())
status=st.sidebar.multiselect("Filtrar por Status", df_rh["Status de Emprego"].unique())
departamentos=st.sidebar.multiselect("Filtra por Departamento",df_rh["Departamento"].unique())
cargos=st.sidebar.multiselect("Filtra por Cargo",df_rh["Cargo"].unique())


# Fazendo o slider 
salario_max = df_rh["Salário"].max()
salario_min=df_rh["Salário"].min()
max_salario=st.sidebar.slider("Salários", salario_min, salario_max, salario_max)


st.divider()

# Aplicando os filtros
df_filtrado= df_rh.copy()


#Isin é o método do pandas para a verificação se o Dataframe contém o(s) valor(es) especificado(s).
if generos:
    df_filtrado = df_filtrado[df_filtrado["Gênero"].isin(generos)]

if status:
    df_filtrado=df_filtrado[df_filtrado["Status de Emprego"].isin(status)]

if departamentos:
    df_filtrado=df_filtrado[df_filtrado["Departamento"].isin(departamentos)]

if cargos:
    df_filtrado=df_filtrado[df_filtrado["Cargo"].isin(cargos)]

# Integrando o filtro do slider salário com os demais
df_filtrado = df_filtrado[df_filtrado["Salário"]<=max_salario]

# Verificando se há dados
if df_filtrado.empty:
    st.warning("Nenhum dado encontrado com os filtros selecionados.")
    st.stop()

# Mostra os dados sendo filtrados
df_filtrado

# Estatística Descritiva
st.subheader("📊 Estatísticas Descritivas")
coluna = "Salário"
dados = df_filtrado[coluna]

estatisticas ={
    "Média":dados.mean(),
    "Moda":dados.mode().iloc[0] if not dados.mode().empty else np.nan,
    "Mediana": dados.median(),
    "Desvio Padrão": dados.std(),
    "Assimetria": stats.skew(dados),
    "Curtose": stats.kurtosis(dados)
}

df_estatisticas = pd.DataFrame(estatisticas, index=["Valores"]).T
st.dataframe(df_estatisticas.style.format("{:.2f}"))

st.divider()
# Criando o gráfico
st.subheader("📊 Gráficos")

#Histograma
st.plotly_chart(
    px.histogram(df_filtrado, x=coluna, nbins=100,title="Distribuição de Salários")
)

# Boxplot por Cargo
st.plotly_chart(
    px.box(df_filtrado,x="Cargo", y=coluna,title="Boxplot de Salário por Cargo")
)

# Salario por Departamentos (gráfico de pizza)
st.plotly_chart(
    px.pie(df_filtrado,names="Departamento", values=coluna, title="Distribuição de Salário por Departamento")
)


# --- Teste de Normalidade ---
st.subheader("🧪 Teste de Normalidade (Shapiro-Wilk)")

stat, p_value = stats.shapiro(dados)
st.write(f"Estatística do teste: {stat:.4f}")
st.write(f"Valor-p: {p_value:.4f}")

if p_value > 0.05:
    st.success("A distribuição parece normal (p > 0.05).")
else:
    st.warning("A distribuição **não** parece normal (p ≤ 0.05).")