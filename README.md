# 🏠 Projeto Consultor Imobiliário com IA

Sistema inteligente de recomendação de imóveis desenvolvido em **Python + Streamlit**, voltado para análise e recomendação de imóveis com base nas preferências do usuário.

O projeto foi criado com fins **educacionais**, simulando o trabalho de um consultor imobiliário utilizando dados reais em CSV.

---

## 🚀 Funcionalidades

- Upload de arquivo CSV com imóveis
- Filtros por:
  - Tipo de imóvel
  - Número de quartos
  - Faixa de preço
- Visualização dos imóveis filtrados
- Mapa interativo com localização dos imóveis
- Sistema de feedback do usuário
- Interface web simples usando Streamlit

---

## 🗂 Estrutura do Projeto

- `app_streamlit_recomendacao.py` → aplicação principal
- `requirements.txt` → dependências do projeto
- `imoveis.csv` → exemplo de base de dados
- `.streamlit/secrets.toml` → configurações locais (não versionado)
- `feedbacks.txt` → armazenamento de feedbacks

---

## 📦 Tecnologias Utilizadas

- Python 3
- Streamlit
- Pandas
- Folium
- Streamlit-Folium

---

## ▶️ Como executar o projeto

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/SEU_USUARIO/Projeto-Consultor-Imobiliario.git
cd Projeto-Consultor-Imobiliario

conda create -n consultor python=3.10
conda activate consultor

pip install -r requirements.txt

streamlit run app_streamlit_recomendacao.py
```

## Esperado do CSV
id,tipo,preco,quartos,banheiros,metragem,bairro,cidade,estado,latitude,longitude
