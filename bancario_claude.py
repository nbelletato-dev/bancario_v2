def sistema_bancario():
    saldo = 0.0
    extrato_transacoes = []
    saques_realizados = 0
    limite_saques_diarios = 3
    
    def depositar():
        nonlocal saldo
        try:
            valor = float(input("Digite o valor para depósito: R$ "))
            if valor > 0:
                saldo += valor
                extrato_transacoes.append(f"Depósito: + R$ {valor:.2f}")
                print(f"Depósito realizado com sucesso! Novo saldo: R$ {saldo:.2f}")
            else:
                print("Erro: Só é possível depositar valores positivos!")
        except ValueError:
            print("Erro: Digite um valor numérico válido!")
    
    def sacar():
        nonlocal saldo, saques_realizados
        
        if saques_realizados >= limite_saques_diarios:
            print(f"Erro: Limite de {limite_saques_diarios} saques diários atingido!")
            return
        
        while True:
            try:
                entrada = input("Digite o valor para saque: R$ ").strip()
                
                # Verifica se não está vazio
                if not entrada:
                    print("Erro: Digite um valor!")
                    continue
                
                # Substitui vírgula por ponto para aceitar formato brasileiro
                entrada = entrada.replace(',', '.')
                
                valor = float(entrada)
                
                if valor > 0:
                    if valor <= saldo:
                        saldo -= valor
                        saques_realizados += 1
                        extrato_transacoes.append(f"Saque: - R$ {valor:.2f}")
                        print(f"Saque realizado com sucesso! Novo saldo: R$ {saldo:.2f}")
                        print(f"Saques restantes hoje: {limite_saques_diarios - saques_realizados}")
                        break
                    else:
                        print("Erro: Não será possível realizar o saque por falta de saldo!")
                        break
                else:
                    print("Erro: Digite um valor positivo para saque!")
                    
            except ValueError:
                print("Erro: Digite um valor numérico válido! (Ex: 50 ou 50.25)")
            except Exception as e:
                print(f"Erro inesperado: {e}")
                print("Tente novamente.")
    
    def exibir_extrato():
        print("\n" + "="*40)
        print("           EXTRATO BANCÁRIO")
        print("="*40)
        
        if not extrato_transacoes:
            print("Nenhuma transação foi realizada.")
        else:
            for transacao in extrato_transacoes:
                print(transacao)
        
        print("-"*40)
        print(f"Saldo atual: R$ {saldo:.2f}")
        print("="*40 + "\n")
    
    # Menu principal
    while True:
        print("\n" + "="*30)
        print("      BANCO PYTHON")
        print("="*30)
        print("1 - Depositar")
        print("2 - Sacar")
        print("3 - Extrato")
        print("0 - Sair")
        print("-"*30)
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            depositar()
        elif opcao == "2":
            sacar()
        elif opcao == "3":
            exibir_extrato()
        elif opcao == "0":
            print("Obrigado por usar o Banco Python!")
            break
        else:
            print("Opção inválida! Tente novamente.")

# Executar o sistema bancário
if __name__ == "__main__":
    sistema_bancario()