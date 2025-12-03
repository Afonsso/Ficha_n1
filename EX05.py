#Escreva um programa que leia um número inteiro e determine se esse número é par ou ímpar.
numero =int(input("Insira um numero que queira saber se é par ou impar"))
resto = numero % 2

if  resto == 0: 
    print(f"O numero é par")
else:
    print(f"o numero é impar")

