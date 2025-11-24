import streamlit as st
from agent import recomendar  # Importa a função do agent.py
import os

# Configurações do Streamlit
st.set_page_config(page_title="OrderMind - Recomendações Inteligentes", page_icon="🍕", layout="wide")

# Título e descrição
st.title("🍕 OrderMind")
st.markdown("Seu assistente pessoal para sugestões de delivery. Baseado no seu histórico de pedidos!")

# Sidebar com infos (opcional, pra deixar bonito)
with st.sidebar:
    st.header("Sobre")
    st.write("Analisa seu histórico e sugere opções personalizadas.")
    st.write(f"DB usado: {os.path.basename(next((p for p in ['ordermind.db', 'database.db'] if os.path.exists(p)), 'N/A'))}")

# Inicializa histórico de mensagens na sessão (pra chat contínuo)
if "messages" not in st.session_state:
    st.session_state.messages = []

# Exibe histórico de mensagens
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input do usuário
if prompt := st.chat_input("O que você quer comer hoje? (ex: 'Algo diferente' ou 'Japonês rapidinho')"):
    # Adiciona mensagem do usuário ao histórico
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Gera recomendação
    with st.chat_message("assistant"):
        with st.spinner("Pensando na sua recomendação..."):
            recomendacao = recomendar(prompt)
        st.markdown(recomendacao)

    # Adiciona resposta ao histórico
    st.session_state.messages.append({"role": "assistant", "content": recomendacao})

# Rodapé
st.markdown("---")
st.caption("Desenvolvido por Jean Kovalski, usando Groq + OpenAI + Streamlit | Dados simulados de 5000 pedidos")