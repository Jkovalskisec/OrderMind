import pandas as pd
import sqlite3
import random

def criar_dataset():
    random.seed(42)

    categorias = ["japonesa", "fastfood", "saudavel", "asiatica", "italiana", "brasileira"]

    restaurantes = {
        "japonesa": ["Sushi do Bairro", "Tokyo Express", "Sushi Premium", "Koni Mania", "Nigiri House"],
        "fastfood": ["Burger King", "McDonald's", "Habib's", "Giraffas", "Bob's"],
        "saudavel": ["Poke House", "Green Life", "Salada Mix", "Natural Bowl"],
        "asiatica": ["Tailandês do Chef", "Yakissoba Raiz", "Pad Thai Express", "Ramen do Beco"],
        "italiana": ["Pizza Suprema", "Spoleto", "Cantina do Nonno"],
        "brasileira": ["Comida de Casa", "Feijão Amigo", "Churrasco Mineiro", "PF do Dia"]
    }

    data = []

    for _ in range(5000):
        cat = random.choices(categorias, weights=[45, 12, 15, 12, 8, 8])[0]
        restaurante = random.choice(restaurantes[cat])

        data.append({
            "user_id": 1,
            "restaurante": restaurante,
            "categoria": cat,
            "valor": round(random.uniform(28, 92), 2),
            "horario": f"{random.randint(11, 22):02d}:{random.choice(['00', '15', '30', '45'])}",
            "dia_semana": random.choice(["segunda","terça","quarta","quinta","sexta","sábado","domingo"]),
            "avaliacao": random.choices([3,4,5], weights=[5,15,80])[0]
        })

    df = pd.DataFrame(data)

    conn = sqlite3.connect("ordermind.db")
    df.to_sql("pedidos", conn, if_exists="replace", index=False)
    conn.close()

    print("Banco criado: 5000 pedidos simulados")

if __name__ == "__main__":
    criar_dataset()
