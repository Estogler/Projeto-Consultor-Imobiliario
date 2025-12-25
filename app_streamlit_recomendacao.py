import streamlit as st
import pandas as pd
import json
from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI
import os
import folium
from streamlit_folium import folium_static
from datetime import datetime

# ================== CONFIG API ==================
if "OPENAI_API_KEY" in st.secrets:
    os.environ["OPENAI_API_KEY"] = st.secrets["OPENAI_API_KEY"]
else:
    st.error("🚨 A chave OPENAI_API_KEY não foi encontrada em st.secrets.")
    st.stop()

llm = ChatOpenAI(model="gpt-4")

# ================== UI ==================
st.set_page_config(page_title="Sistema de Recomendação de Imóveis com IA", layout="wide")
st.title("🏠 Sistema Inteligente de Recomendação de Imóveis – João Pessoa (PB)")

uploaded_file = st.file_uploader("📤 Envie o arquivo de imóveis (.csv)", type="csv")
preferencias_json = st.file_uploader("📥 Preferências do usuário (JSON opcional)", type="json")

preferencias_usuario = {}
if preferencias_json:
    preferencias_usuario = json.load(preferencias_json)

# ================== PROCESSAMENTO ==================
if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # 🔧 NORMALIZA COLUNAS
    df.columns = df.columns.str.strip().str.lower()

    # 🔧 PADRONIZA NOMES
    mapa = {
        "id": "id",
        "tipo": "tipo",
        "preco": "preco",
        "quartos": "quartos",
        "endereco": "endereco",
        "bairro": "bairro",
        "latitude": "latitude",
        "longitude": "longitude"
    }

    df = df.rename(columns=mapa)

    st.subheader("🔍 Prévia dos imóveis")
    st.dataframe(df)

    # ================== FILTROS ==================
    st.subheader("🎯 Preferências")

    tipo = st.selectbox("Tipo de imóvel", sorted(df["tipo"].unique()))
    quartos = st.slider("Quartos mínimos", 1, 5, 2)
    preco_min = st.number_input("Preço mínimo", value=200000)
    preco_max = st.number_input("Preço máximo", value=1500000)

    if st.button("🔎 Recomendar imóveis"):
        filtrado = df[
            (df["tipo"] == tipo) &
            (df["quartos"] >= quartos) &
            (df["preco"] >= preco_min) &
            (df["preco"] <= preco_max)
        ]

        dados = "\n".join([
            f"{r['id']} | {r['tipo']} | {r['bairro']} | R${r['preco']} | {r['quartos']} quartos"
            for _, r in filtrado.iterrows()
        ])

        agente = Agent(
            role="Consultor Imobiliário de João Pessoa",
            goal="Recomendar imóveis ideais ao cliente",
            backstory="Especialista no mercado imobiliário da Paraíba",
            llm=llm,
            verbose=True
        )

        tarefa = Task(
            description=f"""
            Preferências do cliente:
            Tipo: {tipo}
            Quartos mínimos: {quartos}
            Preço: {preco_min} a {preco_max}

            Imóveis disponíveis:
            {dados}
            """,
            expected_output="Lista dos 3 melhores imóveis com justificativa",
            agent=agente
        )

        crew = Crew(agents=[agente], tasks=[tarefa])
        resultado = crew.kickoff()

        st.subheader("🏡 Recomendações")
        st.markdown(resultado)

        # ================== MAPA ==================
        st.subheader("🗺️ Mapa dos imóveis")

        mapa = folium.Map(
            location=[df["latitude"].mean(), df["longitude"].mean()],
            zoom_start=12
        )

        for _, r in filtrado.iterrows():
            folium.Marker(
                [r["latitude"], r["longitude"]],
                popup=f"{r['tipo']} - R${r['preco']}",
                tooltip=r["bairro"],
                icon=folium.Icon(icon="home")
            ).add_to(mapa)

        folium_static(mapa, width=900, height=600)

        # ================== FEEDBACK ==================
        st.subheader("📣 Feedback")
        feedback = st.text_area("Comentário do usuário")

        if st.button("💾 Salvar feedback"):
            with open("feedbacks.txt", "a", encoding="utf-8") as f:
                f.write(f"{datetime.now()}\n{feedback}\n\n")
            st.success("Feedback salvo!")
