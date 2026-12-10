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

valor = 25.00
total_assentos = 0
qtd_reservado = 0
qtd_livre = 0
perc_reservado = 0.0
perc_livre = 0.0
total_arrecadado = 0.0

while True:
    erro = False

    def validacao(valor, tipo):
        # if valor > 12 and tipo == "linha":
        #    mensagem = "Valor acima do limite!"
        # if valor > 10 and tipo == "coluna":
        #    mensagem = "Valor acima do limite!"
        return valor < 0

    def saudacao():
        print("Olá usuário, seja bem vindo!")
        print("Escolha abaixo sua fileira e assento: \n")

    def entrada_assento():
        linha = int(input("Digite a fila do seu assento: "))
        if validacao(linha, "linha"):
            return None
        coluna = int(input("Digite o numero do seu assento: "))
        if validacao(coluna, "coluna"):
            return None
        return linha, coluna

    def exibir_assentos(matriz):
        print()
        for linha in range(len(matriz)):
            for coluna in range(len(matriz[0])):
                print(f" {matriz[linha][coluna]}", end=" ")
                if (linha + 1) < 10:
                    fila = "0" + str(linha + 1)
                else:
                    fila = str(linha + 1)
            print(f"- Fila {fila}", end=" ")
            print()
        print("\n 01 02 03 04 05 06 07 08 09 10 11 12\n")

    def entrada_coordenada(linha, coluna):
        if assentos[linha - 1][coluna - 1] == 0:
            assentos[linha - 1][coluna - 1] = 1
            print("Lugar reservado com sucesso!")
        else:
            print("\nEste lugar já está reservado! Tente outro.\n")

    def calc_total_e_reservados(matriz):
        total = 0
        reservados = 0
        for linha in range(len(matriz)):
            for coluna in range(len(matriz[0])):
                if matriz[linha][coluna] == 1:
                    reservados += 1
                total += 1
        return total, reservados

    def calc_porcentagems(total_assentos, qtd_reservado):
        perc_reservado = (qtd_reservado / total_assentos) * 100
        perc_livre = ((total_assentos - qtd_reservado) / total_assentos) * 100
        return perc_reservado, perc_livre

    def calc_arrecadacao(valor, qtd_reservado):
        total = valor * qtd_reservado
        return total

    def resumo_final(
        qtd_reservado,
        qtd_livre,
        perc_reservado,
        perc_livre,
        total_assentos,
        total_arrecadado,
    ):
        print("\nResumo final:")
        print(f"Total de assentos na sala: {total_assentos}.")
        print(
            f"Quantidade de assentos reservados  => {qtd_reservado} | {perc_reservado:.1f}%"
        )
        print(f"Quantidade de assentos disponiveis => {qtd_livre} | {perc_livre:.1f}%")
        print(f"Valor total arrecadado: R$ {total_arrecadado:.2f}")

    try:
        exibir_assentos(assentos)
        saudacao()
        resumo = entrada_assento()
        if resumo is None:
            print("Valor negativo digitado, programa finalizando...")
            resumo_final(
                qtd_reservado,
                qtd_livre,
                perc_reservado,
                perc_livre,
                total_assentos,
                total_arrecadado,
            )
            break
        else:
            linha, coluna = resumo
        entrada_coordenada(linha, coluna)
        total_assentos, qtd_reservado = calc_total_e_reservados(assentos)
        perc_reservado, perc_livre = calc_porcentagems(total_assentos, qtd_reservado)
        total_arrecadado = calc_arrecadacao(valor, qtd_reservado)
        qtd_livre = total_assentos - qtd_reservado
    except IndexError:
        print("Posição selecionada fora dos limites da sala! Tente novamente.")
    except ValueError:
        print("Não foi digitado um valor válido! Tente novamente.")
print("\nFim do programa.")
