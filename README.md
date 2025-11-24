
# OrderMind 🍣🤖

---

Bem-vindo ao **OrderMind** – o agente de IA que transforma seu histórico de pedidos em sugestões personalizadas de delivery, como um “iFood turbinado com GenAI”! 🚀  
Projeto criado após entrevista no **Programa de Estágio GenAI do iFood**, onde testei upsell/cross-sell via IA. Em vez de só falar, construí: analisa 5k pedidos simulados, sugere opções reais (com preços e tempos) e roda em chat via Streamlit.

---

## 🎯 O Que É?
Imagine: você ama sushi (pediu 2k+ vezes), mas quer variar?  
OrderMind puxa seu histórico do SQLite, usa **Groq** pra respostas rápidas ou **OpenAI** para pedidos mais criativos, e sugere algo como:

> "Ramen do Asahi por R$35, 25min entrega! 🍜"  

Evita receitas caseiras – foca em deliveries reais, potencializando ticket médio em 15-20%.

**Demo rápida:**  
```bash
streamlit run app.py
--------------------------------------------------------------------------------------

🚀 Features

Análise de Histórico: Pandas + SQLite; resumo de categorias favoritas, total de pedidos e ticket médio.

GenAI Híbrida: Groq rápido + OpenAI criativo; fallback automático se quota acabar.

Prompt Engineering: Conversa casual, emojis, até 3 opções por pedido.

UI Simples: Chat interativo no Streamlit com histórico de mensagens.

Robustez: Paths dinâmicos para DB e tratamento de erros (quota, DB, etc).
-------------------------------------------------------------------------------------
🛠️ Tech Stack
Componente	Tech	Por quê?
Core	Python 3.12, LangChain	Orquestra modelos e prompts
IA	Groq + OpenAI	Velocidade (Groq) + Criatividade (OpenAI)
DB	SQLite + Pandas	Simula 5k pedidos reais (categorias: japonesa, fastfood, saudável)
UI	Streamlit	MVP rápido e chat interativo
Ambiente	dotenv, venv	Chaves seguras e isolamento de dependências
-------------------------------------------------------------------------------------

Como Rodar

Clone o repositório:

git clone https://github.com/jkovalskisec/OrderMind


Entre na pasta e crie o venv:

cd Projeto_OrderMind
python -m venv venv
venv\Scripts\activate  # Windows


Instale dependências: pip install -r requirements.txt


Gere o DB: python ordermind.db.py


Rode o app: streamlit run app.py


Abra localhost:8501 no navegador e comece a usar o chat! 🚀
-----------------------------------------------------------------------------------
📄 requirements.txt
streamlit==1.32.0
langchain-groq==0.1.0
langchain-openai==0.1.0
pandas==2.1.0
python-dotenv==1.0.0
----------------------------------------------------------------------------------

MIT License – [link](https://opensource.org/licenses/MIT)

Feito por Jean Kovalski (Estudante de Engenharia de Segurança Cibernética | Futuro Dev GenAI)
