# ⚽ Previsor de Resultados - Premier League

Este é um projecto em **Streamlit** que prevê os resultados de jogos de futebol da Premier League com base em estatísticas passadas.

## 🚀 Como executar localmente

1. Clonar o repositório:
   ```bash
   git clone https://github.com/teu-usuario/previsor-futebol.git
   cd previsor-futebol
   ```

2. Instalar dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Executar a aplicação:
   ```bash
   streamlit run app.py
   ```

## 🌐 Como publicar no Streamlit Cloud

1. Criar repositório no GitHub.  
2. Fazer upload dos ficheiros (`app.py`, `matches.csv`, `requirements.txt`, `README.md`).  
3. Ir a [Streamlit Cloud](https://share.streamlit.io/), ligar ao GitHub e lançar a aplicação.  

## 📊 Funcionalidades

- Seleção de duas equipas da Premier League.  
- Cálculo de médias de golos marcados e sofridos.  
- Modelo **Poisson** para prever probabilidades de vitória, empate e derrota.  
- Visualização em percentagens e gráfico de barras.  
