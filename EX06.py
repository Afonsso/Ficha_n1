#Crie um conversor de segundos para horas/minutos/segundos! Você deve pedir ao usuário que indique um determinado número de segundos. Em seguida, converta esse valor em segundos para o número correspondente de horas, minutos e segundos
Tempo=int(input("Indique o numero de segundos que você pretenda saber a hora, minutos e segundos"))
horas=int(Tempo//3600)
resto=int(Tempo %3600)
minutos=resto//60
segundos=resto%60
print(f"{horas}horas, {minutos}minutos, {segundos}segundos")