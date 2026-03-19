def verificar_parenteses(expressao):
    pilha = []

    for char in expressao:
        if char == '(':
            pilha.append(char)
        elif char == ')':
            if len(pilha) == 0:
                return "Inválido"
            pilha.pop()

    if len(pilha) == 0:
        return "Válido"
    else:
        return "Inválido"


expressao = input("Digite a expressão: ")
print(verificar_parenteses(expressao))