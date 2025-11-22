class ContaBancaria :
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor

            print(f"Deposito de R${valor} realizado!")

        else:
            print("Valor inválido!")

    def sacar(self, valor):
        if valor <= 0:
            print("Valor inválido!")

        elif valor > self.saldo:
            print("Saldo insuficiente para essa transação.")

        else:
            self.saldo -= valor
            print(f"Saque de R${valor} realizado com sucesso!")

    def tranferir(self, outra_conta, valor):
        if valor <= 0:
            print("Valor inválido.")

        elif valor > self.saldo:
            print("Saldo insuficiente!")
        else:
            self.saldo -= valor
            outra_conta.depositar(valor)
            print(f"Transferencia de R${valor} realizada para {outra_conta.titular}.")

    def extrato(self):
        print(f"Titular: {self.titular} | Saldo R${self.saldo}")

    


#======================================
#Menu do sistema
#======================================



contas = {}

def criar_conta():
    nome = input("Nome do tutular: ")
    conta = ContaBancaria(nome)
    contas [nome] = conta
    print("Conta criada com sucesso!")

def acesso_conta():
    nome = input("Nome do titular: ")
    if nome not in contas:
        print("Conta não encontrada: ")
        return
    
    conta = contas[nome]


    while True:

        print("\n-------Menu do sistema---------")
        print("1 - Depositar")
        print("2 - Sacar")
        print("3 - Transferir")
        print("4 - Ver extrato")
        print("5 - Voltar")

        opcao = input("Escolha: ")

        if opcao == "1":
            valor = float(input("Valor do depósito: "))
            conta.depositar(valor)

        elif opcao == "2":
            valor = float(input("Valor do saque: "))
            conta.sacar(valor)

        elif opcao == "3":
            destino = input("Transferir pra quem? ")
            if destino not in contas:
                print("Conta destino não existe!")
            else:
                valor = float(input("Valor da transferência: "))
                conta.transferir(contas[destino], valor)

        elif opcao == "4":
            conta.extrato()

        elif opcao == "5":
            break
        else:
            print("Opção inválida!")


#Menu principal

while True:

    print("\n=== SISTEMA BANCÁRIO ===")
    print("1 - Criar conta")
    print("2 - Acessar conta")
    print("3 - Sair")

    escolha = input("Escolha: ")

    if escolha == "1":
        criar_conta()
    elif escolha == "2":
        acesso_conta()
    elif escolha == "3":
        print("Saindo...")
        break
    else:
        print("Opção inválida!")




        

       

       
        