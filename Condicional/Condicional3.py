resposta_do_usuario = input("Você precisa empacotar a bagagem ? (escreva, sim ou não) ")

if resposta_do_usuario ==  "sim":
    print("Nos podemos ajudar você a empacotar a sua bagagem !")
    
elif resposta_do_usuario == "envelope":
    print("Nos temos muitos tamanhos de envelopes para sua escolha.")
    
elif resposta_do_usuario == "copias":
    copias = input("Você gostaria de quantas copias ? (Escreva um numero!) ")
    print("Aqui estão as {} copias".format(copias))
    
else:
    print("Por favor volte aundo você precisar empacotar sua bagagem. Obrigado.")
    
    