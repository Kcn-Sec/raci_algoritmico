while True:
    try:
        n = int(input("Digite um número inteiro positivo: "))
        if n > 0:
            break 
        else:
            print("Por favor, digite um número maior que zero.")
    except ValueError:
        print("Entrada inválida! Digite apenas números inteiros.")
numeros = []
soma = 0
for i in range(1, n + 1):
    numeros.append(str(i)) 
    soma += i
expressao = " + ".join(numeros)
print(f"\nOutput: {expressao} = {soma}")

n = 0
while n <= 0:
    n = int(input("Digite um número inteiro positivo: "))
    if n <= 0:
        print("Entrada inválida. Tente novamente.")
soma = 0
expressao = ""
for i in range(1, n + 1):
    soma = soma + i
    if i == 1:
        expressao = str(i)
    else:
        expressao = expressao + " + " + str(i)
print("Output:", expressao, "=", soma)