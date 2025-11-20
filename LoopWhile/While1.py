import random

numero = random.randint(1,10)

adivinhou_corretamente = False

while adivinhou_corretamente != True:
    adivinhou = input("Adivinhe um numero entre 1 e 10: ")
    if int(adivinhou) == numero:
        print("Você adivinhou {}. Isso esta correto ! Você venceu!".format(adivinhou))
        adivinhou_corretamente = True
    else: 
        print("Você adivinhou {}. O numero correto foi {}, tente novamente.".format(adivinhou, numero))