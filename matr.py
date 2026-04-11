linhas = int(input("Digite a quantidade de linhas: "))
for i in range(1, linhas + 1):
    conteudo_linha = ""
    for j in range(1, i + 1):
        conteudo_linha = conteudo_linha + j + " "
    print(conteudo_linha)