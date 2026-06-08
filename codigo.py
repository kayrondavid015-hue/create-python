import pandas as pd

dados = {
    'nota' : [5, 7, 8, 4, 9, 6, 3, 10, 2, 8, 5, 6],
    'faltas' : [10, 2, 1, 12, 9, 5, 15, 8, 20, 1, 3, 2],
    'horas_estudo' : [2, 5, 6, 1, 6, 4, 1, 5, 0, 6, 5, 3],
    'passou' : [0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1] # 0 = nao  sim = 1
}

df = pd.DataFrame(dados)

X = df[['nota', 'faltas', 'horas_estudo']]
y = df['passou']

from sklearn.model_selection import train_test_split
X_treino, X_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.25)

from sklearn.linear_model import LogisticRegression

modelo = LogisticRegression()
modelo.fit(X_treino, y_treino)

previsoes = modelo.predict(X_teste)

from sklearn.metrics import accuracy_score
print("precisao: ", accuracy_score(y_teste, previsoes))

novo = pd.DataFrame([[6, 3, 3]], columns=['nota', 'faltas', 'horas_estudo'])
resultado = modelo.predict(novo)
print("Resultado: ", resultado)
print("Coeficientes: ", modelo.coef_)