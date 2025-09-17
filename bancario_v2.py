def validar_inteiro(mensagem):
    """Valida entrada de número inteiro"""
    entrada = input(mensagem).strip()
    if not entrada.isdigit():
        return None
    return int(entrada)

def validar_float(mensagem):
    """Valida entrada de número decimal (float)"""
    entrada = input(mensagem).strip()
    if not entrada.replace(".", "", 1).isdigit():
        return None
    return float(entrada)

def depositar(conta, valor):
    if valor > 0:
        conta["saldo"] += valor
        conta["extrato"] += f"Depósito: R$ {valor:.2f}\n"
        print("Depósito realizado com sucesso!")
    else:
        print("Valor inválido para depósito!")

def sacar(conta, *, valor, limite, numero_saques, limite_saques):
    if valor <= 0:
        print("Valor inválido para saque!")
    elif valor > conta["saldo"]:
        print("Operação falhou! Você não tem saldo suficiente.")
    elif valor > limite:
        print("Operação falhou! O valor do saque excede o limite.")
    elif numero_saques >= limite_saques:
        print("Operação falhou! Número máximo de saques excedido.")
    else:
        conta["saldo"] -= valor
        conta["extrato"] += f"Saque: R$ {valor:.2f}\n"
        conta["numero_saques"] += 1
        print("Saque realizado com sucesso!")

def exibir_extrato(saldo, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

def criar_usuario(usuarios):
    cpf = input("Informe o CPF (somente números): ").strip()
    if any(usuario["cpf"] == cpf for usuario in usuarios):
        print("Já existe usuário com esse CPF!")
        return

    nome = input("Informe o nome completo: ").strip()
    data_nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ").strip()
    endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): ").strip()

    usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco})
    print("Usuário criado com sucesso!")

def criar_conta(agencia, numero_conta, usuarios, contas):
    cpf = input("Informe o CPF do usuário: ").strip()
    usuario = next((u for u in usuarios if u["cpf"] == cpf), None)

    if usuario:
        conta = {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario, "saldo": 0, "extrato": "", "numero_saques": 0}
        contas.append(conta)
        print("Conta criada com sucesso!")
    else:
        print("Usuário não encontrado!")

def listar_contas(contas):
    for conta in contas:
        print("=" * 40)
        print(f"Agência: {conta['agencia']}")
        print(f"C/C: {conta['numero_conta']}")
        print(f"Titular: {conta['usuario']['nome']}")

def main():
    AGENCIA = "0001"
    LIMITE = 500
    LIMITE_SAQUES = 3
    usuarios = []
    contas = []
    numero_conta = 1

    menu = """
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [nu] Novo usuário
    [nc] Nova conta
    [lc] Listar contas
    [q] Sair

    => """

    while True:
        opcao = input(menu).lower().strip()

        if opcao == "d":
            numero = validar_inteiro("Número da conta: ")
            if numero is None:
                print("Número de conta inválido!")
                continue

            conta = next((c for c in contas if c["numero_conta"] == numero), None)
            if not conta:
                print("Conta não encontrada!")
                continue

            valor = validar_float("Valor do depósito: ")
            if valor is None:
                print("Valor inválido!")
                continue

            depositar(conta, valor)

        elif opcao == "s":
            numero = validar_inteiro("Número da conta: ")
            if numero is None:
                print("Número de conta inválido!")
                continue

            conta = next((c for c in contas if c["numero_conta"] == numero), None)
            if not conta:
                print("Conta não encontrada!")
                continue

            valor = validar_float("Valor do saque: ")
            if valor is None:
                print("Valor inválido!")
                continue

            sacar(
                conta,
                valor=valor,
                limite=LIMITE,
                numero_saques=conta["numero_saques"],
                limite_saques=LIMITE_SAQUES,
            )

        elif opcao == "e":
            numero = validar_inteiro("Número da conta: ")
            if numero is None:
                print("Número de conta inválido!")
                continue

            conta = next((c for c in contas if c["numero_conta"] == numero), None)
            if conta:
                exibir_extrato(conta["saldo"], extrato=conta["extrato"])
            else:
                print("Conta não encontrada!")

        elif opcao == "nu":
            criar_usuario(usuarios)

        elif opcao == "nc":
            criar_conta(AGENCIA, numero_conta, usuarios, contas)
            numero_conta += 1

        elif opcao == "lc":
            listar_contas(contas)

        elif opcao == "q":
            break

        else:
            print("Operação inválida, por favor selecione novamente.")

if __name__ == "__main__":
    main()
