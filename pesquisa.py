excelente = 0
ruim = 0

for i in range(50):  # depois muda para 50
    print(f"\nEntrevistado {i+1}")

    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))

    print("Opinião:")
    print("1 - EXCELENTE")
    print("2 - BOM")
    print("3 - RUIM")

    opiniao = int(input("Digite a opção: "))

    # estrutura de decisão
    if opiniao == 1:
        excelente += 1
    elif opiniao == 3:
        ruim += 1

print("\nRESULTADO DA PESQUISA")
print("Quantidade de EXCELENTE:", excelente)
print("Quantidade de RUIM:", ruim)