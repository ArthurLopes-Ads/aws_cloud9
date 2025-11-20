resposta_do_usuario = input("Você gostaria de comprar selos, comprar envelopes ou fazer copias ? ")
if resposta_do_usuario == "selos":
    print("Nos temos muitos designs de selos para sua escolha.")
elif resposta_do_usuario == "envelope":
    print("Nos temos muitos tamanhos de envelopes para sua escolha.")
elif resposta_do_usuario == "copias":
    copias = input("Quantas copias você gostaria de fazer? (Escolha um numero) ")
    print("Aqui estão as {} copias.".format(copias))
else:
    print("Obrigado, por favor volte novamente.")