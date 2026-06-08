import numpy as np
import pandas as pd

np.random.seed(42)

clientes = 200

idades = np.random.randint(18, 70, clientes)

salarios = np.random.randint(1000, 15000, clientes)
salarios = (salarios // 100) * 100


dividas = np.random.randint(0, 10000, clientes)
dividas = (dividas // 100) * 100

historico = np.random.randint(0, 2, clientes)

credito = (
    (salarios > 5000) & (dividas < 5000) & (historico == 1)
).astype(int)

dados = pd.DataFrame({
    "Idade": idades,
    "Salario": salarios,
    "Divida": dividas,
    "Historico": historico,
    "Credito": credito
})
print(dados.head())

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

X = dados[[
    "Idade",
    "Salario",
    "Divida",
    "Historico"
]]
y = dados["Credito"]

X_treino, X_teste, y_treino, y_teste = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

modelo = DecisionTreeClassifier()
modelo.fit(X_treino, y_treino)

previsoes = modelo.predict(X_teste)

from sklearn.metrics import accuracy_score

acuracia = accuracy_score(y_teste, previsoes)
print(acuracia)

novo_Cliente = [[
    25,   #idade
    5000, #Salario
    3000, #divida
    1,    #historico
]]

print(modelo.predict(novo_Cliente))

score = (
    salarios * 0.4
    - dividas * 0.3
    + historico * 300
)