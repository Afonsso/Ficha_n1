#Implemente um simulador do seu peso em outro planeta! O programa deve ler o seu peso na Terra, bem como o código identificador do planeta (entre 1 e 6), e então calcular o seu peso naquele planeta.
Peso_Terra=int(input("Indique o seu peso em (Kg)"))
print("\t1 - Mercúrio")
print("\t2 - Venus")
print("\t3 - Marte")
print("\t4 - Júpiter")
print("\t5 - Saturno")
print("\t6 - Urano")
Planeta=int(input("Indique o código do planeta"))
match Planeta:
    case 1:
        Peso_planeta=float((Peso_Terra * 0.37)/0.98)
        print("O seu peso de {:.2f}".format(Peso_Terra),"kg em Mercúrio seria de{:.2f}".format(Peso_planeta), "kg")
    case 2:
        Peso_planeta=float((Peso_Terra * 0.90)/0.98)
        print("O seu peso de {:.2f}".format(Peso_Terra),"kg em Mercúrio seria de{:.2f}".format(Peso_planeta), "kg")
    case 3:
        Peso_planeta=float((Peso_Terra * 0.37)/0.98)
        print("O seu peso de {:.2f}".format(Peso_Terra),"kg em Mercúrio seria de{:.2f}".format(Peso_planeta), "kg")
    case 4:
        Peso_planeta=float((Peso_Terra * 2.53)/0.98)
        print("O seu peso de {:.2f}".format(Peso_Terra),"kg em Mercúrio seria de{:.2f}".format(Peso_planeta), "kg")
    case 5:
        Peso_planeta=float((Peso_Terra * 1.06)/0.98)
        print("O seu peso de {:.2f}".format(Peso_Terra),"kg em Mercúrio seria de{:.2f}".format(Peso_planeta), "kg") 
    case 6:
        Peso_planeta=float((Peso_Terra * 0.91)/0.98)
        print("O seu peso de {:.2f}".format(Peso_Terra),"kg em Mercúrio seria de{:.2f}".format(Peso_planeta), "kg")
