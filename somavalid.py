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
