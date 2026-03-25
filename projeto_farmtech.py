# Sistema de Agricultura Digital - FarmTech Solutions

# Vetores para armazenar os dados
culturas = ["Milho", "Soja", "Milho"]
lados = [10.0, 8.0, 12.0]
areas = []
insumos = []

def calcular_area(lado):
    return lado * lado

def calcular_insumo(cultura, area):
    if cultura.lower() == "milho":
        quantidade_por_m2 = 2.0
    elif cultura.lower() == "soja":
        quantidade_por_m2 = 1.5
    else:
        quantidade_por_m2 = 0

    return area * quantidade_por_m2

# Gerar automaticamente área e insumo com base nos dados fictícios
for i in range(len(culturas)):
    area = calcular_area(lados[i])
    insumo = calcular_insumo(culturas[i], area)
    areas.append(area)
    insumos.append(insumo)

def inserir_dados():
    print("\n--- ENTRADA DE DADOS ---")
    cultura = input("Digite a cultura (Milho ou Soja): ").strip().lower()

    if cultura != "milho" and cultura != "soja":
        print("Cultura inválida.")
        return

    try:
        lado = float(input("Digite o lado do terreno: "))
        if lado <= 0:
            print("Valor inválido.")
            return
    except:
        print("Erro no valor.")
        return

    area = calcular_area(lado)
    insumo = calcular_insumo(cultura, area)

    culturas.append(cultura.capitalize())
    lados.append(lado)
    areas.append(area)
    insumos.append(insumo)

    print("Dados cadastrados!")

def mostrar_dados():
    print("\n--- DADOS CADASTRADOS ---")

    for i in range(len(culturas)):
        print(f"\nRegistro {i}")
        print(f"Cultura: {culturas[i]}")
        print(f"Lado: {lados[i]} m")
        print(f"Área: {areas[i]} m²")
        print(f"Insumo: {insumos[i]} litros")

def atualizar_dados():
    mostrar_dados()

    try:
        pos = int(input("\nDigite a posição para atualizar: "))
    except:
        print("Erro.")
        return

    if pos < 0 or pos >= len(culturas):
        print("Posição inválida.")
        return

    cultura = input("Nova cultura: ").lower()
    lado = float(input("Novo lado: "))

    area = calcular_area(lado)
    insumo = calcular_insumo(cultura, area)

    culturas[pos] = cultura.capitalize()
    lados[pos] = lado
    areas[pos] = area
    insumos[pos] = insumo

    print("Atualizado!")

def deletar_dados():
    mostrar_dados()

    try:
        pos = int(input("\nDigite a posição para deletar: "))
    except:
        print("Erro.")
        return

    if pos < 0 or pos >= len(culturas):
        print("Posição inválida.")
        return

    culturas.pop(pos)
    lados.pop(pos)
    areas.pop(pos)
    insumos.pop(pos)

    print("Deletado!")

def menu():
    while True:
        print("\n====== MENU ======")
        print("1 - Inserir")
        print("2 - Mostrar")
        print("3 - Atualizar")
        print("4 - Deletar")
        print("5 - Sair")

        op = input("Escolha: ")

        if op == "1":
            inserir_dados()
        elif op == "2":
            mostrar_dados()
        elif op == "3":
            atualizar_dados()
        elif op == "4":
            deletar_dados()
        elif op == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida.")

menu()