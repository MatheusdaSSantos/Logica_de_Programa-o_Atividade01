linhas = 10
colunas = 12
preco = 25.00
total_assentos = linhas * colunas

verde = "\033[92m"
vermelho = "\033[91m"
amarelo = "\033[93m"
ciano = "\033[96m"
negrito = "\033[1m"
reset = "\033[0m"
largura = 50


def criar_sala():
    return [[0 for s in range(colunas)] for s in range(linhas)]


def moeda(valor):
    texto = f"{valor:,.2f}".replace(",", "x").replace(".", ",").replace("x", ".")
    return f"R$ {texto}"


def titulo(texto):
    print(f"{ciano}{negrito}╔{'═' * (largura - 2)}╗")
    print(f"║{texto.lower().center(largura - 2)}║")
    print(f"╚{'═' * (largura - 2)}╝{reset}")


def exibir_sala(sala):
    print(f"\n{amarelo}{negrito}{'Tela'.center(largura)}")
    print(f"{'_' * largura}{reset}\n")


    cabecalho = "     " + "".join(f"{c:>3}" for c in range(colunas))
    print(f"{negrito}{cabecalho}{reset}")
    print("     " + "───" * colunas)

    for i, fila in enumerate(sala):
        celulas = ""
        for assento in fila:
            cor = vermelho if assento == 1 else verde
            celulas += f"{cor}{assento:>3}{reset}"
        print(f"{negrito}{i:>3}{reset} │ {celulas}")

    print(f"\n{verde}0 = Livre{reset}   {vermelho}1 = Ocupado{reset}\n")


def poltrona(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print(f"\n{vermelho}Valor invalido! digite um numero inteiro.{reset}\n")


def exibir_resumo(reservados):
    livres = total_assentos - reservados
    perc_reservados = reservados / total_assentos * 100
    perc_livres = livres / total_assentos * 100
    total = reservados * preco

    print(f"{ciano}=============================".center(largura))
    print(f"{ciano}Resumo final".center(largura))
    print(f"{ciano}=============================".center(largura))
    print(f"\n{vermelho}Assentos reservados ......: {reservados:>3} ({perc_reservados:.2f}%){reset}")
    print(f"{verde}Assentos nao reservados ..: {livres:>3} ({perc_livres:.2f}%){reset}\n")
    print(f"{amarelo}{negrito}Total arrecadado .........: {moeda(total)}{reset}\n")

    print(f"\n{negrito}{'Obrigado e ate a proxima sessao!'.center(largura)}{reset}")

def main():
    sala = criar_sala()
    reservados = 0

    titulo("Cinema - reserva de assentos")
    print(f"Valor por assento: {moeda(preco)}")
    print("Para encerrar, digite um valor negativo.")

    exibir_sala(sala)

    while True:
        print(f"{negrito}Digite a linha e coluna do assento:{reset}")
        linha = poltrona("Linha : ")
        if linha < 0:
            break

        coluna = poltrona("Coluna : ")
        if coluna < 0:
            break

        if linha >= linhas or coluna >= colunas:
            print(
                f"{vermelho}Assento nao existe! "
                f"linhas: 0 a {linhas - 1} | colunas: 0 a {colunas - 1}{reset}"
            )
        elif sala[linha][coluna] == 1:
            print(f"{vermelho}Assento ja esta reservado{reset}")
        else:
            sala[linha][coluna] = 1
            reservados += 1
            print(f"{verde}Assento reservado com sucesso !!{reset}")

        exibir_sala(sala)
    exibir_resumo(reservados)


if __name__ == "__main__":
    main()
