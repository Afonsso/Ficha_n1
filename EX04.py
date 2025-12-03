#Implementar um simulador de índice de massa corporal (versão 1.0), solicitando ao usuário que indique seu peso (em kg) e altura (em metros).Calcule o IMC e apresente-o com precisão de 2 casas decimais.
Peso=int(input("Insira o seu peso em quilos"))
Altura=float(input("Insira a sua altura em metros"))
Imc=float(Peso/(Altura*Altura))
print("O seu Imc é de: {:.2f}".format(Imc))