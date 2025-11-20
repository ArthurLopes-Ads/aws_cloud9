def contas():
    # Soma
    n1 = int(input("Digite o primeiro número para SOMA: "))
    n2 = int(input("Digite o segundo número para SOMA: "))
    adicao = n1 + n2

    # Subtração
    n3 = int(input("\nDigite o primeiro número para SUBTRAÇÃO: "))
    n4 = int(input("Digite o segundo número para SUBTRAÇÃO: "))
    subtracao = n3 - n4

    # Multiplicação
    n5 = int(input("\nDigite o primeiro número para MULTIPLICAÇÃO: "))
    n6 = int(input("Digite o segundo número para MULTIPLICAÇÃO: "))
    multiplicacao = n5 * n6

    # Divisão
    n7 = int(input("\nDigite o primeiro número para DIVISÃO: "))
    n8 = int(input("Digite o segundo número para DIVISÃO: "))
    divisao = n7 / n8

    return adicao, subtracao, multiplicacao, divisao


resultado = contas()
print("\nResultados:")
print("Soma:", resultado[0])
print("Subtração:", resultado[1])
print("Multiplicação:", resultado[2])
print("Divisão:", resultado[3])
