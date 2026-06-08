import pandas as pd
import numpy as np

np.random.seed(42)

n = 200

df = pd.DataFrame({
    "idade": np.random.randint(18, 60, n),
    "Salario": np.random.randint(1500, 8000, n),
})

df["compras"] = ((df["Salario"] / 1000) * 0.8 + (df["idade"] / 10) * 0.5 + np.random.randn(n) * 2).astype(int)

df["compras"] = df["compras"].clip(lower=0)

#print(df.head())

top = df.sort_values(by="compras", ascending=False).head(10)
#print(top)

def classificar(compras):
    if compras < 5:
        return "Baixo"
    elif compras < 10:
        return "Médio"
    else:
        return "Alto"

df["Nível_Cliente"] = df["compras"].apply(classificar)
#print(df.head())

import matplotlib.pyplot as plt

contagem = df["Nível_Cliente"].value_counts()

contagem.plot(kind="bar")
plt.title("Tipos de Clientes")
plt.xlabel("Categoria")
plt.ylabel("Quantidade")
plt.show()