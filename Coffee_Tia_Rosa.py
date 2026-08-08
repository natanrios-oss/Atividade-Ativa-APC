# 1. Banco de dados simulado na mémoria
cardapio = {
    101: {"nome": "Café Coado Manualmente", "preco": 8.00, "categoria": "Bebidas"},
    102: {"nome": "Café Expresso", "preco": 5.00, "categoria": "Bebidas"},
    103: {"nome": "Coxinha", "preco": 6.00, "categoria": "Comidas"},
    104: {"nome": "Bolo de Chocolate c/ Cobertura Granulada", "preco": 10.50, "categoria": "Sobremesas"},
    105: {"nome": "Suco de Laranja Natural", "preco": 6.50, "categoria": "Bebidas"},
    106: {"nome": "Pão de queijo", "preco": 3.00, "categoria": "Comidas"},
    107: {"nome": "Bolo de Fubá", "preco": 5.50, "categoria": "Sobremesas"},
    108: {"nome": "Brigadeiro", "preco": 1.00, "categoria": "Sobremesas"},
    109: {"nome": "Misto Quente", "preco": 7.00, "categoria": "Comidas"},
    110: {"nome": "Pastel de Carne", "preco": 6.00, "categoria": "Comidas"}
    }

clientes = {} # Formato: {cpf: {"nome": ..., "pontos": ...}}
vendas = []   # Lista para armazenar o hitórico de pedidas


# 2. Funções do Sistema (A, B, C)
def exibir_cardapio():
    print("n--- CARDÁPIO TIA ROSA ---")
    print(f"{'COD':<6} | {'ITEM':<30} | {'PRECO':<8}")
    print("-" * 50)
    for cod, info in cardapio.items():
        print(f"{cod:<6} | {info['nome']:<30} | R${ info['preco']:>6.2f}")
    print("-" * 50)

def cadastrar_cliente():
    print("\n--- CADASTRO DE CLIENTE ---")
    cpf = input("Digite o CPF do cliente (apenas números): ").strip()
    
    if cpf in clientes:
        print("Cliente já cadastrado!")
        return
        
    nome = input("Nome completo: ").strip()
    clientes[cpf] = {"nome": nome, "pontos": 0}
    print(f"Cliente {nome} cadastrado com sucesso!")

def registrar_pedido():
    print("\n--- NOVO PEDIDO ---")
    exibir_cardapio()
    
    itens_pedido = []
    total = 0.0
    
    while True:
        try:
            cod = int(input("\nDigite o código do item (ou 0 para finalizar): "))
            if cod == 0:
                break
            if cod in cardapio:
                item = cardapio[cod]
                qtd = int(input(f"Quantidade de '{item['nome']}': "))
                subtotal = item["preco"] * qtd
                total += subtotal
                itens_pedido.append({"nome": item["nome"], "qtd": qtd, "subtotal": subtotal})
                print(f"Adicionado: {qtd}x {item['nome']} (R$ {subtotal:.2f})")
            else:
                print("Código inválido!")
        except ValueError:
            print("Digite um número válido.")
            
    if not itens_pedido:
        print("Pedido cancelado (nenhum item selecionado).")
        return

    # Regra de Fidelidade (Ex: R$ 10,00 = 1 ponto)
    cpf = input("\nCPF do cliente para pontuação (Pressione Enter para pular): ").strip()
    if cpf in clientes:
        pontos_ganhos = int(total // 10)
        clientes[cpf]["pontos"] += pontos_ganhos
        print(f"{pontos_ganhos} pontos adicionados à conta de {clientes[cpf]['nome']}!")

    # Registra a venda
    venda = {"itens": itens_pedido, "total": total}
    vendas.append(venda)
    
    print(f"\nPEDIDO FINALIZADO! Total a pagar: R$ {total:.2f}")


# 3. Menu Principal e Execução
def menu_principal():
    while True:
        print("\n====================================")
        print("  COFFEE SHOPS TIA ROSA - v1.0   ")
        print("====================================")
        print("1. Ver Cardapio")
        print("2. Cadastrar Cliente")
        print("3. Registrar Novo Pedido")
        print("4. Relatório de Vendas (Gerência)")
        print("5. Sair")
        print("====================================")
        
        opcao = input("Escolha uma opção (1-5): ").strip()
        
        if opcao == '1':
            exibir_cardapio()
        elif opcao == '2':
            cadastrar_cliente()
        elif opcao == '3':
            registrar_pedido()
        elif opcao == '4':
            print(f"\nTotal de vendas no dia: {len(vendas)}")
            faturamento = sum(v["total"] for v in vendas)
            print(f"Faturamento total: R$ {faturamento:.2f}")
        elif opcao == '5':
            print("\nEncerrando o sistema... Bom trabalho!")
            break
        else:
            print("Opção inválida! Digite um número de 1 a 5.")
            
if __name__ == "__main__":
    menu_principal()
