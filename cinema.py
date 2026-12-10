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
        linha = ""
        coluna = ""
        print("Olá usuário, seja bem vindo!")
        print("Escolha abaixo as coordenadas do seu assento: \n")
        linha = int(input("Digite a fila do seu assento: "))
        erro = validacao(linha, "linha", erro)
        if erro:
            return linha, coluna, erro
        coluna = int(input("Digite o numero do seu assento: "))
        erro = validacao(coluna, "coluna", erro)
        if erro:
            return linha, coluna, erro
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
        if assentos[linha-1][coluna-1] == 0:
            assentos[linha-1][coluna-1] = 1
        else:
            print("Este lugar já está reservado!\n")

    def validacao(valor, tipo, erro):
        #if valor > 12 and tipo == "linha":
        #    mensagem = "Valor acima do limite!"
        #if valor > 10 and tipo == "coluna":
        #    mensagem = "Valor acima do limite!"
        if valor < 0:
            erro = True
        return erro

    exibir_assentos(assentos)
    linha, coluna, erro = saudacao(erro)
    if erro:
        print("Valor negativo digitado, programa finalizando...")        
        break
    entrada_coordenada(linha, coluna)
print("Fim do programa.")
