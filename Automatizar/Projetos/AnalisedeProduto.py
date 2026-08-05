from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X = [
    [120, -10, 2],
    [95, -5, 3],
    [80, 0, 2],
    [60, -8, 5],
    [150, 5, 2],
    [70, 2, 3],
    [40, -12, 4],
    [110, 8, 1],
    [20, 15, 8],
    [35, 10, 7],
    [15, -5, 10],
    [45, 20, 5],
    [25, 5, 6],
    [10, 0, 3],
    [65, 18, 9],
    [30, -10, 12]
]

y = [
    1, 1, 1, 1,
    1, 1, 1, 1,
    0, 0, 0, 0,
    0, 0, 0, 0
]

X_treino, X_teste, y_treino, y_teste = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
)

modelo = DecisionTreeClassifier(random_state=42)

modelo.fit(X_treino, y_treino)

previsoes = modelo.predict(X_teste)

acuracia = accuracy_score(y_teste, previsoes)

print("Resultados corretos:", y_teste)
print("Previsões do modelo:", previsoes)
print(f"Acurácia: {acuracia * 100:.0f}%")
