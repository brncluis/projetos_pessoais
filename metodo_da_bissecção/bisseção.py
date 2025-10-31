
import os; os.system('cls')

#Função x**2 - 2
# Antônio Gabriel Batista Orrico
# Luis Henrique Alves Sampaio Santos
# Luiz Henrique Lins da Costa
# Matheus Assis de Souza Jácome
# 
#
#

x1 = float(input("Digite o primeiro ponto do intervalo desejado: "))
x2 = float(input("Digite o segundo ponto do intervalo desejado: "))
parada = float(input("Digite o criterio de parada: "))
paradamaior = parada * 0.9
paradamenor = parada *1.1


print(f"o intervalo desejado foi [{x1,x2}]")

yx1 = x1**2 - 2
yx2 = x2**2 -2 

if yx1*yx2 >= 0:
    print("O intervalo escolhido não apresenta raiz")

else:
    interacao = 0
    while True:
        interacao += 1
        media = (x1 + x2) /2
        ymedia = media**2 - 2
        

        if paradamenor > ymedia and ymedia < paradamaior:
            print(f"A raiz aproximada foi encontrada: {media} com um total de {interacao} interações")
            break
        else:
            if (ymedia < 0 and yx1 < 0) or (ymedia > 0 and yx1 > 0): 
                x1 = media
                yx1 = ymedia 

            elif (ymedia < 0 and yx2 < 0) or (ymedia > 0 and yx2 > 0):
                    x2 = media
                    yx2 = ymedia 
