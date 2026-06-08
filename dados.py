import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

dados = {
    'renda' : [1000, 1200, 1500, 2500, 2700, 3000, 4000, 5000, 6500, 7000],
    'visitas_site' : [2, 3, 4, 5, 6, 7, 8, 10, 11, 12],
    'comprou' : [0, 0, 0, 1, 1, 1, 1, 1, 1, 1]
}

df = pd.DataFrame(dados)

extra = pd.DataFrame({
    'renda' : [2000, 2200, 2500, 3000],
    'visitas_site' : [10, 9, 8, 2],
    'comprou' : [1, 1, 0, 0]
})

df = pd.concat([df, extra], ignore_index=True)

X = df[['renda', 'visitas_site']]
y = df['comprou']

from sklearn.neighbors import KNeighborsClassifier
modelo = KNeighborsClassifier(n_neighbors=3)
modelo.fit(X, y)

x_min, x_max = X['renda'].min() - 500, X['renda'].max() + 500
y_min, y_max = X['visitas_site'].min() - 1, X['visitas_site'].max() + 1
xx, yy = np.meshgrid(np.linspace(x_min, x_max, 200), np.linspace(y_min, y_max, 200))

Z = modelo.predict(np.c_[xx.ravel(), yy.ravel()])
Z = Z.reshape(xx.shape)

plt.contourf(xx, yy, Z, alpha=0.3)

plt.scatter(X['renda'], X['visitas_site'], c=y)

plt.xlabel('Renda')
plt.ylabel('Visitas ao Site')
plt.title('Classificação com KNN')
plt.show()

novo = [[3000, 2]]
print("Vai comprar?", modelo.predict(novo))