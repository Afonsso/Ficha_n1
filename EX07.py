#Implementa um programa que funcione como um pequeno simulador cardíaco de estresse, quando um atleta desenvolve atividade física.
Sexo=input("Indique o seu sexo (M/F)")
Idade=int(input("Indique a sua idade"))
if Sexo == "M"or"m":
    Fcm=220-Idade
    print(f"FCM igual a :{Fcm}")
elif Sexo == "F"or"f":
    Fcm=226-Idade
    print(f"FCM igual a :{Fcm}BPM")
else:
    print("Introduza M ou F")

 