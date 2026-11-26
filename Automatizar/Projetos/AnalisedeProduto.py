"""
Análise de produto com Árvore de Decisão (scikit-learn).

Pergunta: este produto vai ter boa saída no próximo mês?

Cada produto é descrito por 3 informações:
  - vendas_mes        : unidades vendidas no último mês
  - variacao_preco    : quanto o preço mudou no mês, em % (negativo = desconto)
  - semanas_estoque   : há quantas semanas o lote está parado no estoque

Os dados são SIMULADOS (gerados por este script, com uma regra de negócio e
um pouco de ruído), só para estudar o algoritmo. Com dados reais de vendas,
o mesmo código funciona trocando a função gerar_dados() pela leitura do CSV.

Como usar:
  pip install scikit-learn pandas matplotlib
  python AnalisedeProduto.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

COLUNAS = ["vendas_mes", "variacao_preco", "semanas_estoque"]


def gerar_dados(qtd=400, semente=42):
    """Cria uma base fictícia de produtos com o resultado 'boa saída' (1) ou não (0)."""
    rng = np.random.default_rng(semente)
    vendas = rng.integers(5, 160, qtd)
    variacao = rng.integers(-20, 21, qtd)
    semanas = rng.integers(1, 13, qtd)

    # Regra de negócio usada para simular o resultado:
    # vende mais quem já vende bem, tem desconto e não está encalhado.
    pontuacao = vendas / 10 - variacao / 4 - semanas + rng.normal(0, 1.5, qtd)
    boa_saida = (pontuacao > 3).astype(int)

    return pd.DataFrame({
        "vendas_mes": vendas,
        "variacao_preco": variacao,
        "semanas_estoque": semanas,
        "boa_saida": boa_saida,
    })


def main():
    dados = gerar_dados()
    X, y = dados[COLUNAS], dados["boa_saida"]

    X_treino, X_teste, y_treino, y_teste = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    # max_depth=3 deixa a árvore pequena o bastante para ser lida por uma pessoa
    modelo = DecisionTreeClassifier(max_depth=3, random_state=42)
    modelo.fit(X_treino, y_treino)

    previsoes = modelo.predict(X_teste)
    acuracia = accuracy_score(y_teste, previsoes)
    vn, fp, fn, vp = confusion_matrix(y_teste, previsoes).ravel()

    print(f"Produtos na base: {len(dados)} (treino: {len(X_treino)}, teste: {len(X_teste)})")
    print(f"Acurácia no teste: {acuracia:.0%}")
    print(f"Acertou {vp} de boa saída e {vn} de baixa saída; errou {fp + fn}.")

    print("\nO que mais pesou na decisão:")
    for nome, peso in sorted(zip(COLUNAS, modelo.feature_importances_), key=lambda p: -p[1]):
        print(f"  {nome:16s} {peso:.0%}")

    novo = pd.DataFrame([[90, -10, 3]], columns=COLUNAS)
    resultado = modelo.predict(novo)[0]
    print("\nProduto novo: 90 vendas no mês, 10% de desconto, 3 semanas em estoque")
    print("Previsão:", "boa saída" if resultado == 1 else "baixa saída")

    plt.figure(figsize=(16, 8))
    plot_tree(
        modelo,
        feature_names=["Vendas no mês", "Variação de preço (%)", "Semanas em estoque"],
        class_names=["Baixa saída", "Boa saída"],
        filled=True, rounded=True, impurity=False, fontsize=10,
    )
    plt.title("Árvore de decisão: o produto vai ter boa saída?")
    plt.tight_layout()
    plt.savefig("arvore_decisao.png", dpi=150)
    print("\nGráfico da árvore salvo em arvore_decisao.png")


if __name__ == "__main__":
    main()
