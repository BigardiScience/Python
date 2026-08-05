from sklearn.tree import DecisionTreeClassifier

dados = [[1,8],
         [4,6],
         [7,3],
         [2,10],
         [8,0],
         [5,1],
         ]

resultado = [0,0,1,0,1,1]

#Criaçãp do modelo de IA
modelo = DecisionTreeClassifier(random_state=42)

#Treinando IA (Basicamente um comando para ela procurar padrões)
modelo.fit(dados,resultado)

novo_aluno = [[5,7],
              [5,3],
              [2,4],
              [1,10],
              [10,2],
              ]

previsoes = modelo.predict(novo_aluno)

print(previsoes)
