Peso=int(input("Insira o seu peso em quilos"))
Altura=float(input("Insira a sua altura em metros"))
Imc=float(Peso/(Altura*Altura))
print("O seu Imc é de: {:.2f}".format(Imc))
match Imc:
               case _ if Imc < 18.5:
                    print("Abaixo do peso")
               case _ if 18.5 <= Imc <= 24.9:
                    print("Peso normal")
               case _ if 25 <= Imc <= 29.9:
                    print("Excesso de peso")
               case _ if 30 <= Imc <= 34.9:
                    print("Obesidade Grau I")
               case _ if 35 <= Imc <= 39.9:
                    print("Obesidade Grau II")
               case _ if Imc >= 40:
                    print("Obesidade Mórbida")
