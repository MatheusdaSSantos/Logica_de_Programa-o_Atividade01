assentos = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
]

while True:
    erro = False

    def saudacao(erro):
        print("Olá usuário, seja bem vindo!")
        print("Escolha abaixo as coordenadas do seu assento: \n")
        linha = int(input("Digite a fila do seu assento: "))
        erro = validacao(linha, "linha", erro)
        coluna = int(input("Digite o numero do seu assento: "))
        erro = validacao(coluna, "coluna", erro)
        print()
        return linha, coluna, erro

    def exibir_assentos(matriz):
        for linha in range(len(matriz)):
            for coluna in range(len(matriz[0])):
                print(f" {matriz[linha][coluna]}", end=" ")
            print(f"- Fila {linha + 1:2}", end=" ")
            print()
        print(" 01 02 03 04 05 06 07 08 09 10 11 12\n")

    def entrada_coordenada(linha, coluna):
        if assentos[linha][coluna] == 0:
            assentos[linha][coluna] = 1
        else:
            print("Este lugar já está reservado!\n")

    def validacao(valor, tipo, erro):
        mensagem = ""
        if valor > 12 and tipo == "linha":
            mensagem = "Valor acima do limite!"
        if valor > 10 and tipo == "coluna":
            mensagem = "Valor acima do limite!"
        if valor < 0:
            erro = True
        return erro, mensagem

    exibir_assentos(assentos)
    linha, coluna, erro = saudacao(erro)
    erro = validacao(linha, coluna, erro)
    if erro:
        break
    entrada_coordenada(linha, coluna)
