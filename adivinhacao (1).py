#importância da biblioteca
import random
#sorteio do numero aleatorio
numero = random.randint(0,10)
errou = True
tentativas = 1
while (tentativas <= 3):
    print("tentativas",tentativas)
    chute = int(input("Digite seu chute (0 a 10)  "))
    if chute == numero:
        print("Parabens, você é o bonzão mesmo")
        errou = False
        break
    else:
        print("Errou")
    tentativas = tentativas +1

if errou == True:
    print("o numero sorteado era:",numero)
print("o numero sorteado era:",numero)
print("FIM DE JOGO")