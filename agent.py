import sqlite3
import pandas as pd
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate  # Import corrigido para LangChain 0.2+
from dotenv import load_dotenv
from datetime import datetime
import os

# Carrega variáveis de ambiente
load_dotenv()
print("GROQ_API_KEY carregada?:", bool(os.getenv("GROQ_API_KEY")))

# Modelos
try:
    gpt4o = ChatOpenAI(model="gpt-4o-mini", temperature=0.5)
    print("GPT-4o-mini carregado com sucesso.")
except Exception as e:
    print(f"Erro ao carregar GPT-4o-mini: {e}")
    gpt4o = None

try:
    groq = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.6)
    print("Groq carregado com sucesso.")
    # Teste rápido do Groq
    teste_resposta = groq.invoke("Me fale uma sugestão de jantar hoje")
    print("Resposta de teste do Groq:")
    print(teste_resposta.content)
    print("Teste OK")
except Exception as e:
    print(f"Erro ao carregar Groq: {e}")
    groq = None

def analisar_historico():
    try:
        conn = sqlite3.connect("ordermind.db")
        query = """
        SELECT categoria, COUNT(*) as total, ROUND(AVG(valor),2) as ticket_medio
        FROM pedidos
        WHERE user_id = 1
        GROUP BY categoria
        ORDER BY total DESC
        """
        df = pd.read_sql_query(query, conn)
        conn.close()
        if not df.empty:
            return df.iloc[0]["categoria"], int(df.iloc[0]["total"]), df.to_string(index=False)
        else:
            raise ValueError("Nenhum dado encontrado")
    except Exception as e:
        print(f"Erro ao analisar histórico: {e}")
        # Fallback se banco não existir ou erro
        return "japonesa", 2250, "japonesa → 2250+\nfastfood → ~600\nsaudavel → ~550"

def escolher_modelo(mensagem: str):
    palavras_complexas = ["diferente", "surpreenda", "cansado", "não sei", "algo novo", "variar"]

    try:
        if gpt4o and any(p in mensagem.lower() for p in palavras_complexas):
            return gpt4o
        else:
            return groq
    except:
        return groq


def recomendar(mensagem: str):
    cat_fav, qtd, tabela = analisar_historico()
    hora = datetime.now().strftime("%H:%M")

    modelo = escolher_modelo(mensagem)

    prompt = PromptTemplate.from_template("""
Você é o OrderMind, um agente inteligente de recomendação de comida.

O usuário ama comida {cat_fav} (já pediu {qtd} vezes).
Resumo do histórico:
{tabela}

Ele escreveu às {hora}: "{mensagem}"

Regras:
- Fale de forma natural, como app de delivery.
- Sugira até 3 opções reais ou bem realistas.
- Termine sempre com uma pergunta para engajar.
- Responda em português brasileiro.
""")

    chain = prompt | modelo

    try:
        resposta = chain.invoke({
            "cat_fav": cat_fav,
            "qtd": qtd,
            "tabela": tabela,
            "mensagem": mensagem,
            "hora": hora
        })
        return resposta.content

    except Exception as e:
        print("Erro com GPT, tentando fallback no Groq:", e)

        chain = prompt | groq
        resposta = chain.invoke({
            "cat_fav": cat_fav,
            "qtd": qtd,
            "tabela": tabela,
            "mensagem": mensagem,
            "hora": hora
        })
        return resposta.content

    except Exception as e:
        print(f"Erro na invocação do modelo: {e}")
        return "Desculpe, ocorreu um erro ao gerar a recomendação. Tente novamente!"

if __name__ == "__main__":
    print("INICIANDO AGENTE...")
    print("Imports OK")
    print("OrderMind está rodando!")
    mensagem_teste = "Hoje quero algo diferente"
    print(f"Testando com mensagem: {mensagem_teste}")
    recomendacao = recomendar(mensagem_teste)
    print("Recomendação:")
    print(recomendacao)