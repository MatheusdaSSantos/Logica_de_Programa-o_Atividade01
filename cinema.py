linhas = 10
colunas = 12
preco = 25.00
largura = 40

sala = []
for l in range(linhas):
    sala.append([0] * colunas)

reservados = 0


def sala_cinema():
    print()
    print("Tela".center(largura))
    print(f"{'_' * (largura)}")
    print()
    print("     ", end="")
    for c in range(colunas):
        print(f"{c:4}", end="")
    print()
    print()
    for l in range(linhas):
        print(f"{l:4} ", end="")
        for c in range(colunas):
            print(f"{sala[l][c]:4}", end="")
        print()
    print()
sala_cinema()


while True:
    try:
        linha = int(input("Linha: "))
        if linha < 0:
            break
        coluna = int(input("coluna: "))
        if coluna < 0:
            break
    except ValueError:
        print(" Digite apenas numeros inteiros!")
        continue

    if linha >= linhas or coluna >= colunas:
        print("Esse assento não existe!")
    elif sala[linha][coluna] == 1:
        print("Assento já reservado!")
    else:
        sala[linha][coluna] = 1
        reservados += 1
        print("Reservado com sucesso!")
    sala_cinema()


total = linhas * colunas
livres = total - reservados

print("\n ==== Resultado ====")
print(f"Reservados: {reservados} ({reservados / total * 100:.1f}%)")
print(f"Livre: {livres} ({livres / total * 100:.1f}%)")
print(f"Total arrecadado: R${reservados * preco:.2f} ")
