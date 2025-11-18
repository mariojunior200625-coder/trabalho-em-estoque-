estoque = []
id_contador = 1

def exibir_menu():
    print("\n=== MINI-ERP: ESTOQUE ===")
    print("1. Cadastrar Produto")
    print("2. Excluir Produto")
    print("3. Relatório de Estoque")
    print("4. Sair")

def cadastrar_produto():
    global id_contador
    nome = input("Nome: ").strip()
    categoria = input("Categoria: ").strip()
    preco = float(input("Preço (R$): ").replace(',', '.'))
    quantidade = int(input("Quantidade: "))

    estoque.append({
        "id": id_contador,
        "nome": nome,
        "categoria": categoria,
        "preco": preco,
        "quantidade": quantidade
    })
    id_contador += 1
    print(f"Produto '{nome}' cadastrado com sucesso!")

def excluir_produto():
    if not estoque:
        print("Estoque vazio.")
        return
    id_excluir = int(input("ID do produto a excluir: "))
    for i, produto in enumerate(estoque):
        if produto["id"] == id_excluir:
            del estoque[i]
            print(f"Produto ID {id_excluir} excluído.")
            return
    print("Produto não encontrado.")

def mostrar_relatorio():
    if not estoque:
        print("Estoque vazio.")
        return
    print(f"{'ID':<4} | {'Nome':<20} | {'Qtd':<5} | {'Preço (R$)':<10}")
    for p in estoque:
        print(f"{p['id']:<4} | {p['nome']:<20} | {p['quantidade']:<5} | R$ {p['preco']:<10.2f}")

def main():
    while True:
        exibir_menu()
        opcao = input("Opção (1-4): ").strip()
        if opcao == '1':
            cadastrar_produto()
        elif opcao == '2':
            excluir_produto()
        elif opcao == '3':
            mostrar_relatorio()
        elif opcao == '4':
            print("Encerrando...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
