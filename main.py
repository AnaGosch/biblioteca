import minhas_funcoes.funcoes_biblioteca as fn
import minhas_funcoes.funcoes_menu as fnMenu
from datetime import datetime

print("\n")
#!customização de menu
welcome = "Bem-vinda ao Bosque da Literatura"
texto = f"✧ {welcome} ✧"
brilho = ("✦ ✧ " * len(texto))[:len(texto)].strip()
print(brilho.center(len(texto)))
print(texto)
print(brilho.center(len(texto)))
formato = "%d/%m/%Y %H:%M:%S"
datehour = datetime.now().strftime(formato)
print("\nO que deseja fazer para começar hoje?")
print(f"""
            Data e hora: 
        {datehour}\n""")
input("Pressione qualquer tecla: ")

while True:
    try:
        print("""
    ✦ ✧ ✦ Menu de Opções ✦ ✧ ✦
        :･ﾟ✧ *:･ﾟ✧ *:･ﾟ✧
        *:･ﾟ.✧:･ﾟ.✧ *:･.:･ﾟ. 
        ┊　　┊　　┊　　┊ 
        ┊　　┊　　┊　　❀ 
        ┊　　┊　　✧ 
        ┊　　❀ 
        ✧
    ୨୧⠀Tecle:

    1 - Instruções
    2 - Cadastrar
    3 - Informações
    4 - Empréstimos
    5 - Devoluções
    6 - Pesquisar Livro
    7 - Relatório
    0 - Sair
    """)
        menu = int(input("O que deseja? "))
        #!Instruções
        if menu == 1:
            print("""
    ✦ ✧ ✦ Instruções ✦ ✧ ✦
    ⋆ ˚｡⋆˚⸜(♡ ॑ᗜ ॑♡)⸝ ˚⋆｡˚ ⋆
    Para ter mais informações sobre:
    1 - Cadastrar
    2 - Informações
    3 - Empréstimos
    4 - Devoluções
    5 - Pesquisar Livro
    6 - Relatório
                """)
            select = int(input("Tecle o número desejado: "))
            print(fnMenu.instrucoes(select))
            input("Pressione qualquer tecla: ")
        #!Cadastrar
        elif menu == 2:
            print("""
    ✦ ✧ ✦ ✧ ✦ Cadastrar ✦ ✧ ✦ ✧ ✦
    ౨ৎ ₊˚ 𓍢ִ໋ ⬷ ♡ ⊹₊⬷  ₊˚ 𓍢⋆౨ৎ˚
    Tecle:
    1 - Cadastrar Usuário
    2 - Cadastrar Livro
                """)
            select = int(input("Tecle o número desejado: "))
            #!Usuário
            if select == 1:
                nome = str(input("Digite o nome do novo usuário: "))
                sobrenome = str(input(f"Qual o sobrenome de {nome}? "))
                email = str(input(f"Digite o email de {nome}: "))
                if fn.confereLetra(nome) and fn.confereLetra(sobrenome) and fn.confereEmail(email):
                    print(fn.cadastraDado([nome.strip(),sobrenome.strip(),email,"ativo"], "users/users.txt"))
            #!Livro
            elif select == 2:
                titulo = str(input("Digite o nome do livro: "))
                autor = str(input("Digite o nome do autor: "))
                ano = str(input("Digite qual ano foi lançada está edição do livro: "))
                edicao = str(input("Digite, numericamente, qual a edição do livro: "))
                editora = str(input("Digite qual a editora do livro: "))
                classif = str(input("Digite qual a classificação do livro: "))
                gen = str(input("Digite qual o genêro do livro: "))
                if fn.confereLetra(titulo) and fn.confereLetra(classif) and fn.confereLetra(gen) and fn.confereNum(ano) and fn.confereNum(edicao):                
                    print(fn.cadastraDado([titulo.strip(), autor.strip(), ano.strip(), edicao.strip(), editora.strip(), classif.strip(), gen.strip(), "ativo"], "livros/livros.txt"))
            input("Pressione qualquer tecla: ")
        #!Informações
        elif menu == 3:
            print("""
    ✦ ✧ ✦ Informações ✦ ✧ ✦
        ﮩ٨ـﮩﮩ٨ـ♡ﮩ٨ـﮩﮩ٨ـ
    Tecle:
    1 - Livros
    2 - Usuários
    3 - Empréstimos
                """)
            select = int(input("Tecle o número desejado: "))
            #!Livros
            if select == 1:
                fn.exibirLivros(fn.lerDados("livros/livros.txt"))
                #!Usuários
            elif select == 2:
                fn.exibirUsuarios(fn.lerDados("users/users.txt"))
            #!Empréstimos
            elif select == 3:
                fn.exibirEmprestimos(fn.lerDados("emprestimos/emprestimos.txt"))
            input("Pressione qualquer tecla: ")
        #!Empréstimos
        elif menu == 4:
            print("""
    ✦ ✧ ✦ Empréstimos ✦ ✧ ✦
        ⢀⣀⠀⠀⠀⢀⣄⠘⠀⠀⣶⡿⣷⣦⣾⣿⣧
        ⢺⣾⣶⣦⣰⡟⣿⡇⠀⠀⠻⣧⠀⠛⠀⡘⠏
        ⠈⢿⡆⠉⠛⠁⡷⠁⠀⠀⠀⠉⠳⣦⣮⠁⠀
        ⠀⠀⠛⢷⣄⣼⠃⠀⠀⠀⠀⠀⠀⠉⠀⠠⡧
        ⠀⠀⠀⠀⠉⠋⠀⠀⠀⠠⡥⠄⠀⠀⠀⠀⠀
                """)
            idUser = int(input("Digite qual o id do usuário: "))
            idLivro = int(input("Digite qual o id do livro: "))
            print(fn.emprestimo(idUser,idLivro))
            input("Pressione qualquer tecla: ")
        #!Devoluções
        elif menu == 5:
            print("""
    ✦ ✧ ✦ Devoluções ✦ ✧ ✦
        ⠀⠀⠀⠀⣀⡤⢤⣄⠀⣠⡤⣤⡀⠀⠀⠀
        ⠀⠀⢀⣴⢫⠞⠛⠾⠺⠟⠛⢦⢻⣆⠀⠀
        ⠀⠀⣼⢇⣻⡀⠀⠀⠀⠀⠀⠀⢸⡇⢿⣆⠀
        ⠀⢸⣯⢦⣽⣷⣄⡀⠀⢀⣴⣿⣳⣬⣿⠀
        ⢠⡞⢩⣿⠋⠙⠳⣽⢾⣯⠛⠙⢹⣯⠘⣷
        ⠀⠈⠛⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠋⠁⠀⠀
                """)
            idUser = int(input("Digite qual o id do usuário: "))
            idLivro = int(input("Digite qual o id do livro: "))
            print(fn.devolveLivro(idLivro,idUser))
            input("Pressione qualquer tecla: ")
        #!Pesquisar Livro
        elif menu == 6:
            print("""
    ✦ ✧ ✦ Pesquisar Livro ✦ ✧ ✦
            (,,> ᴗ <,,)
                """)
            busca = str(input("Digite o que procura num titulo: ")).lower()
            print(fn.buscaTitulo(busca))
            input("Pressione qualquer tecla: ")
        #!Gerar Relatório
        elif menu == 7:
            print(fn.gerarRelatorio())
            input("Pressione qualquer tecla: ")
        #!Sair
        elif menu == 0:
            print("""
Espero que tenha gostado do tempo no
    ❀° ┄─────────────────────────╮
        Bosque da Literatura
    ╰──────────────────────────┄ °❀
    Você será sempre bem - vinda!!!
    (ﾉ>ω<)ﾉ :｡･:*:･ﾟ’★,｡･:*:･ﾟ’☆
            """)
            break
    except ValueError:
        print("Digite apenas números.")
    except fn.BibliotecaError as erro:
        print(erro)
    except fnMenu.MenuError:
        print("Nenhuma instrução.")
    except FileNotFoundError:
        print("Arquivo de dados não encontrado.")