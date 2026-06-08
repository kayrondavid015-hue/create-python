import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import random

#Semana de companha
semanas = 10

#Cnadidatos e porcentagem inicial
candidatos = {
    "Kayron": [30],
    "Alejandro": [25],
    "Laura": [20],
    "Alvaro": [15],
    "Indecisos": [10]
}

#Eventos possiveis
eventos = [
    ("Debate excelente", 3),
    ("Escândalo politico", -4),
    ("Crescimento nas pesquisas", 2),
    ("Fake news", -3),
    ("Grande apoio popular", 4),
    ("Entrevista ruim", -2)
]

#Simulação da campanha
for semana in range(semanas):
    print(f"\n Semana {semana + 1}")

    indecisos_atuais = candidatos["Indecisos"][-1]

    for nome in candidatos:
        print(nome, len(candidatos[nome]))

        if nome == "Indecisos":
            continue

        #Ultima porcentagem
        ultimo = candidatos[nome][-1]

        #Mudança aleatoria
        variacao = np.random.randint(-2, 3)

        #evento especial
        if random.random() < 0.4:

            evento, impacto = random.choice(eventos)

            print(f"{nome}: {evento} ({impacto})")
            variacao += impacto

        #Chance de ganhar indecisos
        ganho = np.random.randint(0, 3)

        #Não pode pegar mais do que existe
        ganho = min(ganho, indecisos_atuais)

        variacao += ganho

        indecisos_atuais -= ganho

        novo = ultimo + variacao

        novo = max(novo, 1)

        #Salva resultado
        candidatos[nome].append(novo)

    #Atualiza indecisos
    candidatos["Indecisos"].append(indecisos_atuais)

df = pd.DataFrame({
    "Semana": range(semanas + 1),
    "Kayron": candidatos["Kayron"],
    "Alejandro": candidatos["Alejandro"],
    "Laura": candidatos["Laura"],
    "Alvaro": candidatos["Alvaro"],
    "Indecisos": candidatos["Indecisos"]
})

print(df)

plt.figure(figsize=(12, 6))

for nome in candidatos:
    plt.plot(df["Semana"], df[nome], label=nome)

plt.title("Simulação eleitoral com indecisos")
plt.xlabel("Semanas")
plt.ylabel("Intenção de voto (%)")

plt.legend()

plt.grid(True)

plt.show()