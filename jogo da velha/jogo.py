class Tabuleiro:
    def __init__(self):
        self.grade = [" "] * 9 # posições

    def mostrar(self):
        print("\n")
        print(f"{self.grade[0]} | {self.grade[1]} | {self.grade[2]} ")
        print("---+---+---")
        print(f"{self.grade[3]} | {self.grade[4]} | {self.grade[5]} ")
        print("---+---+---")
        print(f"{self.grade[6]} | {self.grade[7]} | {self.grade[8]} ")
        print("\n")

    def marcar(self,pos,simbolo):
        if self.grade[pos] == " ":
            self.grade[pos] = simbolo
            return True
        return False
    
    def venceu(self, simbolo):
        combinacoes = [
            (0,1,2), (3,4,5), (6,7,8), # linhas
            (0,3,6), (1,4,7), (2,5,8), # colunas
            (0,4,8), (2,4,6) # diargonais
        ]

        for a,b,c in combinacoes:
            if self.grade[a] == self.grade[b] == self.grade[c] == simbolo:
                return True
        return False
        
    def cheio(self):
        return " " not in self.grade
        
class Jogo:
    def __init__(self):
        self.tabuleiro = Tabuleiro()
        self.jogador_atual = "X"

    def alternar_jogador(self):
        self.jogador_atual = "O" if self.jogador_atual == "X" else "X"

    def jogar(self):
        print("==== JOGO DA VELHA ====")
        print("Posições de 0 a 8\n")

        while True:
            self.tabuleiro.mostrar()
            pos = input(f"Jogador {self.jogador_atual}, escolha a posição (0-8): ")

            if not pos.isdigit() or int(pos) not in range(9):
                print("Posição inválida!\n")
                continue

            pos = int(pos)


            if not self.tabuleiro.marcar(pos, self.jogador_atual):
                print("Posição ocupada!\n")
                continue

            # Verifica vitória

            if self.tabuleiro.venceu(self.jogador_atual):
                self.tabuleiro.mostrar()
                print(f"Jogador {self.jogador_atual} venceu!\n")
                break

            # Verifica empate

            if self.tabuleiro.cheio():
                self.tabuleiro.mostrar()
                print("Empate!")
                break
            self.alternar_jogador()

game = Jogo()
game.jogar()
