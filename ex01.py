def inverter_palavra(palavra):
    pilha = []

   
    for char in palavra:
        pilha.append(char)

    
    invertida = ""
    while pilha:
        invertida += pilha.pop()

    return invertida


palavra = input("Digite uma palavra: ").upper()
resultado = inverter_palavra(palavra)
print(f"Palavra invertida: {resultado}")