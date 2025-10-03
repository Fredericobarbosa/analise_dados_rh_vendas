import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from scipy import stats

# Carregando os dados
df = pd.read_excel("./arquivos_analise/vendas_loja_DSM_ADS.xlsx")

st.title("📊 Análise Exploratória de Vendas")

# Calculando Faturamento ( Quantidade vendida * Preço Unitário)
df["Faturamento"] = df["Quantidade"] * df["Preço do Produto"]

# Filtros
lojas = st.multiselect("Filtrar por Loja", df["Nome da Loja"].unique())
produtos = st.multiselect("Filtrar por Produto", df["Produto"].unique())
estados = st.multiselect("Filtrar por Estado", df["Estado"].unique())

# Aplicando filtros
df_filtrado = df.copy()

if lojas:
    df_filtrado = df_filtrado[df_filtrado["Nome da Loja"].isin(lojas)]

if produtos:
    df_filtrado = df_filtrado[df_filtrado["Produto"].isin(produtos)]

if estados:
    df_filtrado = df_filtrado[df_filtrado["Estado"].isin(estados)]

# Verificando se há dados
if df_filtrado.empty:
    st.warning("Nenhum dado encontrado com os filtros selecionados.")
    st.stop()

# Estatísticas Descritivas
st.subheader("📈 Estatísticas Descritivas")
coluna = "Faturamento"
dados = df_filtrado[coluna]

estatisticas = {
    "Média": dados.mean(),
    "Moda": dados.mode().iloc[0] if not dados.mode().empty else np.nan,
    "Mediana": dados.median(),
    "1º Quartil (Q1)": dados.quantile(0.25),
    "2º Quartil (Q2)": dados.quantile(0.5),
    "3º Quartil (Q3)": dados.quantile(0.75),
    "Desvio Padrão": dados.std(),
    "Assimetria": stats.skew(dados),
    "Curtose": stats.kurtosis(dados)
}

df_estatisticas = pd.DataFrame(estatisticas, index=["Valores"]).T
st.dataframe(df_estatisticas.style.format("{:.2f}"))

# Gráficos
st.subheader("📊 Visualizações Gráficas")

# Histograma
st.plotly_chart(
    px.histogram(df_filtrado, x=coluna, nbins=20, title="Distribuição do Faturamento")
)

# Boxplot por Produto
st.plotly_chart(
    px.box(df_filtrado, x="Produto", y=coluna, title="Boxplot do Faturamento por Produto")
)

# Faturamento por Loja
st.plotly_chart(
    px.bar(df_filtrado.groupby("Nome da Loja")[coluna].sum().reset_index(),
           x="Nome da Loja", y=coluna, title="Faturamento Total por Loja")
)

# Faturamento por Estado
st.plotly_chart(
    px.pie(df_filtrado, names="Estado", values=coluna, title="Distribuição de Faturamento por Estado")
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