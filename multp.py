contador = 0
print("Números que são múltiplos de 3 e não são de 5:")
for numero in range(1, 101):
    if (numero % 3 == 0) and (numero % 5 != 0):
        print(numero, end=" ")
        contador += 1
print(f"\n\nTotal de números encontrados: {contador}")