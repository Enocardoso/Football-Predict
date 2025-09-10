import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson

# Carregar os dados
@st.cache_data
def carregar_dados():
    return pd.read_csv("matches.csv")

dados = carregar_dados()

st.title("⚽ Previsor de Resultados - Premier League")

# Seleção das equipas
equipas = sorted(dados["home_team"].unique())
equipa_casa = st.selectbox("Escolhe a equipa da casa:", equipas)
equipa_fora = st.selectbox("Escolhe a equipa visitante:", equipas)

# Função para calcular médias de golos
def estatisticas_equipa(df, equipa):
    jogos_casa = df[df["home_team"] == equipa]
    jogos_fora = df[df["away_team"] == equipa]

    golos_marcados = jogos_casa["home_goals"].sum() + jogos_fora["away_goals"].sum()
    golos_sofridos = jogos_casa["away_goals"].sum() + jogos_fora["home_goals"].sum()
    total_jogos = len(jogos_casa) + len(jogos_fora)

    return golos_marcados / total_jogos, golos_sofridos / total_jogos

media_marcados_casa, media_sofridos_casa = estatisticas_equipa(dados, equipa_casa)
media_marcados_fora, media_sofridos_fora = estatisticas_equipa(dados, equipa_fora)

# Estimativa de golos esperados (Poisson)
golos_esperados_casa = (media_marcados_casa + media_sofridos_fora) / 2
golos_esperados_fora = (media_marcados_fora + media_sofridos_casa) / 2

# Probabilidades de resultado
max_golos = 5
prob_casa, prob_empate, prob_fora = 0, 0, 0

for i in range(0, max_golos+1):
    for j in range(0, max_golos+1):
        p = poisson.pmf(i, golos_esperados_casa) * poisson.pmf(j, golos_esperados_fora)
        if i > j:
            prob_casa += p
        elif i == j:
            prob_empate += p
        else:
            prob_fora += p

# Mostrar resultados
st.subheader("🔮 Previsão de Probabilidades")
st.write(f"✅ Vitória do **{equipa_casa}**: {prob_casa:.1%}")
st.write(f"➖ Empate: {prob_empate:.1%}")
st.write(f"🚨 Vitória do **{equipa_fora}**: {prob_fora:.1%}")

# Gráfico
fig, ax = plt.subplots()
ax.bar(["Vitória Casa", "Empate", "Vitória Fora"], 
       [prob_casa, prob_empate, prob_fora], color=["green", "gray", "red"])
ax.set_ylabel("Probabilidade")
ax.set_title("Previsão de Resultados")
st.pyplot(fig)
