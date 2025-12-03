#Crie um conversor de temperaturas, que converta uma temperatura digitada em °C e converta para °F. A fórmula de conversão é: F = C * 1.8 + 32
graus_celsius=float(input("Temperatura em °C: "))
graus_fahrenheit=graus_celsius * 1.8 + 32
print("A temperatura é de: {:.2f}".format(graus_fahrenheit))


