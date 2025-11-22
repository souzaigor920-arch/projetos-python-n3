import random

class Jogador:
    def __init__(self, nome):
        self.nome = nome
        self.vitorias = 0
        self.derrotas = 0
        self.empates = 0

    def registrar_vitoria(self):
        self.vitorias += 1
    def registrar_derrota(self):
        self.derrotas += 1
    def empate(self):
        self.empate += 1
    def mostrar_placar(self):
        print(f"\n=== PLACAR DE {self.nome} ===")
        print(f"Vitórias: {self.vitorias}")
        print(f"Derrotas: {self.derrotas}")
        print(f"Empates:  {self.empates}")
        print("=========================\n")

class JogoPPT:
    opcoes = ["pedra", "papel", "tesoura"]

    def __init__(self, nome_jogador):
        self.jogador = Jogador(nome_jogador)

    def jogar_rodada(self):
        print("\nEscolha:")
        print("[1] Pedra")
        print("[2] Papel")
        print("[3] Tesoura")

        escolha = input("Sua opção: ")

        if escolha not in ["1", "2", "3"]:
            print("Opção inválida!\n")
            return
        escolha_jogador = self.opcoes[int(escolha) - 1]
        escolha_pc = random.choice(self.opcoes)

        print(f"\nVocê escolheu: {escolha_jogador}")
        print(f"Computador escolheu: {escolha_pc}")

        # Logica

        if escolha_jogador == escolha_pc:
            print("Empate!\n")
            self.jogador.registrar_vitoria()

        else:
            print("Você perdeu!\n")
            self.jogador.registrar_derrota()

    def iniciar(self):
        print("===== Jogo pedra papel tesoura =====")
        
        while True:

            print("1 - Jogar rodada")
            print("2 - Mostrar placar")
            print("3 - Sair")

            opcao = input("Escolha: ")
            if opcao == "1":
                self.jogar_rodada()
            elif opcao == "2":
                self.jogador.mostrar_placar()
            elif opcao == "3":
                print("Saindo...")
                break
            else:
                print("Opção inválida!\n")

nome = input("Digite seu nome: ")
jogo = JogoPPT(nome)
jogo.iniciar()