inventario = ["elmo", "chapeu", "espada", "botas"]
busca = input("Qual item você quer verificar se foi encontrado? ").strip().lower()

for item in inventario:
    if item.lower() == busca:
        print(f"{busca.capitalize()} foi encontrado!")
        break
else:
    print(f"{busca.capitalize()} não foi encontrado no inventário.")
