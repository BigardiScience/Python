from sklearn.tree import DecisionTreeClassifier

listaAprovados = []
listaReprovados = []

while True:
    
    implementar = input("Quer implementar um aluno? ")
    if implementar == "sim":
        notaA = int(input("Qual o valor da primeira nota? "))
        notaB = int(input("Qual o valor da segunda nota? "))
        media = (notaA + notaB) /2
        
        if media >= 7:
            listaAprovados.append(media)
            media = 0
        else:
            listaReprovados.append(media)
            media = 0
    else:
        print(listaAprovados)
        print(listaReprovados)
        break
    
    
##Nem sempre há necessidade de realizar previsibilidade se o código estiver redondo

        