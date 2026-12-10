linhas = 10
colunas = 12
preco = 25.00
largura = 40
vermelho = "\033[91m"
reset = "\033[0m"

sala = []
for l in range(linhas):
    sala.append([0] * colunas)

reservados = 0


def sala_cinema():
    print()
    print("                   Tela".center(largura))
    print(f"           {'_' * (largura)}")
    print()
    print("     ", end="")
    for c in range(colunas):
        print(f"{c:4}", end="")
    print()
    print()
    for l in range(linhas):
        print(f"{l:4} ", end="")
        for c in range(colunas):
            assentos = sala[l][c]
            if assentos == 1:
                print(f"{vermelho}{assentos:4}{reset}", end="")
            else:
                print(f"{assentos:4}", end="")
        print()
    print()


print("Cinema - Reserva de assentos")
print(f"Valor por assentos: R${preco:.2f}")
print(f"Digite um numero negativo para encerrar.\n")

sala_cinema()

while True:
    try:
        linha = int(input("Linhas:"))
        if linha < 0:
            break
        coluna = int(input("Coluna:"))
        if coluna < 0:
            break
    except ValueError:
        print("\nDigite apenas numeros inteiros!\n")
        continue

    if linha >= linhas or coluna >= colunas:
        print("\nEsse assento não existe!\n")
    elif sala[linha][coluna] == 1:
        print("\nAssento já está reservado!\n")
    else:
        sala[linha][coluna] = 1
        reservados += 1
        print("\nReservado com sucesso!\n")

    print("Cinema - Reserva de assentos")
    print(f"Valor por assentos: R${preco:.2f}")
    print(f"Digite um numero negativo para encerrar.")
    sala_cinema()

total = linhas * colunas
livres = total - reservados

print(f"Reservados: {reservados} ({reservados / total * 100:.1f}%)")
print(f"Livres: {livres} ({livres / total * 100:.1f}%)")
print(f"Total arrecado: R${reservados * preco:.2f}")
