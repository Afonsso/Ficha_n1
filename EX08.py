#Escreva um programa que implemente um Simulador de Peso Ideal (versão 2.0!). O algoritmo deve perguntar ao usuário seu gênero (M para masculino e F para feminino) e altura (em cm).
Sexo=input("Introduza o seu sexo (M/F)")
Altura=int(input("Introduza a sua altura em (cm)"))
if Sexo=="M"or"m":
    Pesoideal = float((Altura-100) - (Altura-150)/4)
    print("O seu peso ideal é de:{:.2f}".format(Pesoideal),"Kg")
elif Sexo=="F"or"f":
    Pesoideal = float((Altura-100) - (Altura-150)/2)
    print("O seu peso ideal é de {:.2f}".format(Pesoideal),"Kg")
else:
    print("introduza M ou F")
