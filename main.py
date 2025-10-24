def menu():
    menu = """\n
    [c] Nova Conta
    [l] Listar usuarios
    [n] Novo usuario  
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [q] Sair
    """
    return input(menu)

def criar_usuario(usuarios):
    cpf = input("informe o seu cpf, somente numeros: ")
    usuario = filtrar_usuario(cpf, usuarios)
    
    if usuario:
        print("ja existe usuario com esse cpf")
        return
    
    nome = input("informe o nome completo: ")
    data_de_nascimento = input("informe a data de nascimento (exemplo: 2000/00/00) : ")
    endereco = input("informe o endereço: ")
    
    usuarios.append({
        "nome": nome,
        "cpf": cpf,
        "data_de_nascimento": data_de_nascimento,
        "endereco": endereco
    })
    
    print("Usuario Criado com sucesso")

def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None
    
def criar_conta(agencia, numero_conta, usuarios):
    cpf = input("informe o cpf do usuario: ")
    usuario = filtrar_usuario(cpf, usuarios)
    
    if usuario:
        print("Conta criada com sucesso!!")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}
    
    print("Usuario não encontrado")
    return None

def deposito(saldo, extrato, /):
    print("------------DEPOSITO------------")
    valor = float(input("Informe o valor do depósito: "))
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print("Depósito realizado com sucesso!")
    else:
        print("Operação falhou!, valor inválido")
    
    return saldo, extrato
        
def saque(*, saldo, valor, extrato, numero_saques, limite_saques, limite):  
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques
        
    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")
    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")
    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")
    elif valor > 0:
        saldo -= valor 
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        print("Saque realizado com sucesso!")
    else:
        print("Operação falhou! O valor informado é inválido.")
    
    return saldo, extrato, numero_saques

def extrato_func(saldo, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

def listar_contas(contas):
    for conta in contas:
        linha = f"""\
            Agencia:\t{conta['agencia']}
            C/C:\t\t{conta['numero_conta']}
            Titular:\t{conta['usuario']['nome']}
        """
        print(linha)
        print("=" * 100)
    
def main():
    LIMITE_SAQUES = 3
    AGENCIA = "0001"
    
    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    numero_conta = 1
    usuarios = []
    contas = []
    
    while True:
        opcao = menu()
        
        if opcao == "c":
            conta = criar_conta(AGENCIA, numero_conta, usuarios)
            if conta:
                contas.append(conta)
                numero_conta += 1

        elif opcao == "l":
            listar_contas(contas)

        elif opcao == "n":
            criar_usuario(usuarios)
                        
        elif opcao == "d":
            saldo, extrato = deposito(saldo, extrato)

        elif opcao == "s":
            valor = float(input("Informe o valor do saque: "))
            saldo, extrato, numero_saques = saque(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES,
                limite=limite
            )
        
        elif opcao == "e":
            extrato_func(saldo, extrato)

        elif opcao == "q":
            break
        else:
            print("Operação inválida, por favor selecione novamente a operação desejada")

if __name__ == "__main__":
    main()