class Livro:

    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

    def info(self):
        status = "Disponível" if self.disponivel else "Emprestado"
        print(f"{self.titulo} - {self.autor} | {status}")

class Usuario:
    def __init__(self, nome):
        self.nome = nome
        self.livros_emprestados = []

    def info(self):
        print(f"Usuário: {self.nome}")
        if self.livros_emprestados:
            print("Livros emprestados: ")
            for livro in self.livros_emprestados:
                print(f"    - {livro.titulo}")
        else:
            print("Nenhum livro emprestado")


#---------------------------------------------------------------------------

class Biblioteca:
    def __init__(self):
        self.livros = []
        self.usuarios = []

    def adicionar_livro(self):
        titulo = input("Título do livro: ")
        autor = input("Autor: ")
        self.livros.append(Livro(titulo, autor))
        print("Livro adicionado com sucesso!\n")

    def adicionar_usuario(self):
        nome = input("Nome do usuário: ")
        self.usuarios.append(Usuario(nome))
        print("Usuário registrado!\n")

    def listar_livros(self):
        print("\n===LIVROS===")
        for livro in self.livros:
            livro.info()
        print()

    def listar_usuarios(self):
        print("===USUARIOS===")
        for usuario in self.usuarios:
            usuario.info()
        print()
    
    def emprestar_livro(self):
        nome_usuario = input("Nome do usuário: ")
        usuario = self.buscar_usuario(nome_usuario)

        if not usuario:
            print("Usuário não encontrado!\n")
            return
        
        titulo = input("Título do livro:")
        livro = self.buscar_livro(titulo)

        if not livro:
            print("Livro não encontrado!\n")
            return
        
        if not livro.disponivel:
            print("Livro já emprestado.\n")
            return
        
        livro.disponivel = False
        usuario.livros_emprestados.append(livro)
        print("Emprestimo realizado!\n")

    def devolver_livro(self):
        nome_usuario = input("Usuário: ")
        usuario = self.buscar_usuario(nome_usuario)

        if not usuario:
            print("Ussuário não encontrado.")
            return
        
        titulo = input("Livro a devolver: ")

        for livro in usuario.livros_emprestados:
            if livro.titulo == titulo:
                livro.disponivel = True
                usuario.livros_emprestados.remove(livro)
                print("Devolução realizada!")
                return
        print("Esse usuário não possui esse livro.\n")

    def buscar_livro(self, titulo):
        for livro in self.livros:
            if livro.titulo == titulo:
                return livro
        return None
        
    def buscar_usuario(self, nome):
        for usuario in self.usuarios:
            if usuario.nome == nome:
                return usuario
        return None
        


#menu principal-------------------------------------------------------


biblioteca = Biblioteca()


while True:
    print("=== SISTEMA DA BIBLIOTECA ===")
    print("1 - Adicionar livro")
    print("2 - Registrar usuário")
    print("3 - Listar livros")
    print("4 - Listar usuários")
    print("5 - Emprestar livro")
    print("6 - Devolver livro")
    print("7 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        biblioteca.adicionar_livro()
    elif opcao == "2":
        biblioteca.adicionar_usuario()
    elif opcao == "3":
        biblioteca.listar_livros()
    elif opcao == "4":
        biblioteca.listar_usuarios()
    elif opcao == "5":
        biblioteca.emprestar_livro()
    elif opcao == "6":
        biblioteca.devolver_livro()
    elif opcao == "7":
        print("Saindo...")
        break
    else:
        print("Opção invalida!\n")



