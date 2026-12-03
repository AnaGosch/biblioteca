class BibliotecaError(Exception):
    """Base: o loop pode capturar todos os erros do sistema com ela."""

class ArquivoInvalidoError(BibliotecaError):
    pass

class InstrucaoErradaError(BibliotecaError):
    pass

def lerInt(msg: str):
    """Pede um número inteiro até o usuário digitar certo."""
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Digite apenas números inteiros.")

def tentarAteDarCerto(acao):
    """
    Executa uma ação (função sem argumentos). Se der erro de regra,
    mostra a mensagem e pergunta se quer tentar de novo.
    Se der certo, mostra o resultado e volta pro menu.
    """
    while True:
        try:
            resultado = acao()
            if resultado:
                print(resultado)
            return
        except ArquivoInvalidoError as e:
            print(f"Problema nos dados: {e}")
            return  # repetir não adianta
        except OSError as e:
            print(f"Não foi possível acessar o arquivo: {e}")
            return
        except (BibliotecaError, ValueError, TypeError) as e:
            print(e)
            if input("Tentar de novo? (s/n): ").strip().lower() != "s":
                return
        except Exception as e:  # rede de segurança, sempre por último
            print(f"Erro inesperado: {e}")
            return

def instrucoes(num: int):
    if num < 1 or num > 6:
        raise InstrucaoErradaError("Nenhuma instrução registrada com este número.")
    if num == 1:
        return """
        A função cadastrar faz dois tipos de cadastros:
            (๑•д　•)Huh－？
        1 - Cadastrar Usuário:
            Está opção vai pedir para informar os dados do novo Usuário
            Nome, Sobrenome e email
            Se usuário não estiver cadastrado ele efetuara o cadastro
            Caso o usuário já esteja cadastrado ele informara que já
            foi cadastrado
        2 - Cadastrar Livro:
            Está opção irá pedir, Título do Livro, Autor, ano de lançamento, 
            edição, editora, classificação (por exemplo "Literatura Estrangeira",
            "Gastronomia", "Teologia") e genêro (por exemplo "Romance", "Ficção",
            "História")
            Se o Livro for novo será cadastrado, caso já tenha cadastra deste livro
            será informado que o cadastro já foi realizado.
            Sim nós somos uma biblioteca que armazena apenas uma edição de cada livro!
            Favor não insistir (_　_|||)
            """
    if num == 2:
        return """"
        A função informações te dará a listagem de informações disponíveis.
            ٩(๑> ₃ <)۶♥
        1 - Livros:
            Dará todo catalogo de livros da nossa biblioteca
        2 - Usuários:
            Te dará todos os usuários registrados em nossa biblioteca
            """
    if num == 3:
        return"""
        A função Empréstimos irá pedir o id do livro desejado e o id do usuário
        que está retirando o livro, ambos são números inteiros.
        Se o livro já não tiver sido emprestado ele é emprestado, caso o livro
        esteja indísponivel ele avisa e o usuário pode retirar outro livro
        disponível!!!  ¯|_(ツ)_/¯
            """
    if num == 4:
        return """
        A função Devoluções irá pedir o id do livro a ser devolvido e o id do
        usuário que o está devolvendo, ambos são números inteiros.
        Somente o usuário que retirou o livro pode devolve - lo!
        Se o livro não tiver sendo emprestado...
        ESPERA VOCÊ ROUBOU MEU LIVRO?!?
        (ง •̀_•́)ง‼ Devolve agora
            """
    if num == 5:
        return"""
        A função Pesquisar Livro serve para você pesquisar por um títlo de livro
        ou por parte de um título para ver se temos ele aqui na biblioteca
        ( ˶ˆ ᗜ ˆ˵ )
            """
    if num == 6:
        return"""
            """
#print(instrucoes(5))