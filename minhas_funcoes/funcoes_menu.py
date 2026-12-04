class MenuError(Exception):
    """Base: o loop pode capturar todos os erros do sistema com ela."""

class ArquivoInvalidoError(MenuError):
    pass

class InstrucaoErradaError(MenuError):
    pass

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
    elif num == 6:
        return"""
            Gera um relatório
            """