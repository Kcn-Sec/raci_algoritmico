num_inicial = int(input("Digite o número inicial: "))
num_fim = int(input("Digite o número final: "))
for i in range(num_inicial, num_fim + 1):
    print(f"\n Tabuada do {i}")
    for j in range(1, 11):
        resultado = i * j
        print(f"{i} x {j} = {resultado}")