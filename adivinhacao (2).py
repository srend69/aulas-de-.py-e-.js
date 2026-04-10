#importância da biblioteca
import random
#sorteio do numero aleatorio
numero = random.randint(0,10)

tentativas = 1
while (tentativas <= 3):
    print("tentativas",tentativas)
    chute = int(input("Digite seu chute (0 a 10)  "))

    if chute == numero:
        print("Parabens, você é o bonzão mesmo")
        break
    else:
        print("Errou")
        tentativas = tentativas +1
print("FIM DE JOGO")