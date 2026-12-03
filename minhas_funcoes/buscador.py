#!Imports de Funções
from datetime import datetime, timedelta

#!Excessões de erros
class BibliotecaError(Exception):
    """Base: o loop pode capturar todos os erros do sistema com ela."""

class ArquivoInvalidoError(BibliotecaError):
    pass

class LivroInvalidoError(BibliotecaError):
    pass

class UsuarioInvalidoError(BibliotecaError):
    pass

class DadoDuplicadoError(BibliotecaError):
    pass

class LivroNaoEncontradoError(BibliotecaError):
    pass

class LivroJaEmprestadoError(BibliotecaError):
    pass

class LivroJaDevolvidoError(BibliotecaError):
    pass

class EmprestimoNaoEncontradoError(BibliotecaError):
    pass

class DadoInvalidoError(BibliotecaError):
    pass

class EmailInvalidoError(BibliotecaError):
    pass

#!Funções

def lerDados(nomeArq: str):
    """"
    É uma função onde você chama seu arquivo.txt e ele
    retorna um dicionário onde a linha 0 são os nomes de
    cada um dos itens.
    """
    if not isinstance(nomeArq, str) or not nomeArq.strip():
        raise TypeError("Por favor insira um arquivo.txt existente.")
    with open(nomeArq, 'r', encoding='utf-8') as arquivo:
        dados = arquivo.readlines()
        organiza_dados = []
        for nome in dados:
            colunas = nome.strip("\n").split(';')
            organiza_dados.append(colunas)
            denominacao = []
        denominacao = (organiza_dados[0])
        tamCol = len(colunas)
        tamDados = len(dados)
        dic = []
        for linha in range(1,tamDados):
            linha_dic = {}
            for col in range(tamCol):
                linha_dic[denominacao[col]] =  organiza_dados[linha][col]
            dic.append(linha_dic)
    return dic
#print(lerDados("livros/livros.txt"))

"""
Preciso de uma função que verifique se um dado já existe dentro de um arquivo.txt
para que não se repitam livros ou usuários existentes e ver se o item está ativo
dentro
"""
def dadoExiste(dados: list, nomeArq: str):
    """
    Recebe uma lista de dados sem o id e um arquivo.txt, diz se a lista existe dentro
    retorna True e se a lista não existir retorna False
    """
    if not isinstance(dados, list):
        raise TypeError("dados deve ser uma lista.")
    if not isinstance(nomeArq, str):
        raise TypeError("nome do arquivo deve ser uma string.")
    with open(nomeArq, 'r', encoding='utf-8') as arquivo:
        leArq = arquivo.readlines()
        confere = []
        for nome in leArq:
            colunas = nome.strip("\n").split(';')
            confere.append(colunas)
        del confere[0]
        for i in range(len(confere)):
            del confere[i][0]
        existe = False
        cont = 0
        for i in range(len(confere)):
            if dados == confere[i]:
                cont += 1
        if cont > 0:
            existe = True
    return existe
#linha = ['Fazendo meu filme 1: A estreia de Fani','Paula Pimenta','2008','1','Editora Gutenberg','Literatura Infantojuvenil','Romance','ativo']
#print(dadoExiste(linha,"livros/livros.txt"))

def buscaTitulo(titulo: str):
    """
    Essa é uma função em que você procura pelo nome
    ou parte do nome que esteja no título de um livro e
    ele te retornara todos os livros que contenham o que foi
    escrito e está no seu documento.
    """
    if not isinstance(titulo, str):
        raise TypeError("O título deve ser uma string.")
    if not titulo.strip():
        raise ValueError("Digite pelo menos uma letra para buscar.")
    dic = (lerDados("livros/livros.txt"))
    title = [t["titulo"] for t in dic if titulo.lower() in t["titulo"].lower()]
    if not title:
        raise LivroNaoEncontradoError("Nenhum livro encontrado com esse título.")
    return title
#busca = buscaTitulo("om")
#print(busca)

def pegaID(nomeArq: str):
    dic = lerDados(nomeArq)
    valores_validos = [
        int(livro['id']) for livro in dic 
        if 'id' in livro and str(livro['id']).strip().isdigit()
    ]
    maiorID = max(valores_validos, default=0)
    proxID = maiorID + 1
    return proxID
#print(pegaID("users/test.txt"))
"""
Para cadastrar um cliente preciso receber uma lista com todos os dados menos o ID
dentro da função ele vai pegar o último ID lançado e vai conferir com int
sabendo qual é o último ID ele vai somar mais 1 e acrescentar a ID do novo 
cadastro 
"""

def cadastraDado(dados: list,nomeArq: str):
    """
    Recebe uma lista com todos os dados do cabeçalho, sem ID, e o arquivo.txt
    Atualiza o arquivo e retorna um dicionário com os dados atualizados
    """
    if ";" in dados:
        raise DadoInvalidoError("Não pode ter ; neste campo")
    if not isinstance(dados, list) or not all(isinstance(d, str) for d in dados):
        raise TypeError("dados deve ser uma lista de strings.")
    if any(";" in d for d in dados):
        raise ValueError("Os dados não podem conter o caractere ';'.")
    dic = lerDados(nomeArq)#!precisa do dado antes de dar write no arquivo
    id = pegaID(nomeArq)#!precisa do dado antes de dar write no arquivo
    if dadoExiste(dados, nomeArq):
        raise DadoDuplicadoError("Este dado já foi cadastrado!")
    with open (nomeArq, 'r', encoding='utf-8') as arquivo:
        busca = arquivo.readlines()
        cabecalho = busca[0].strip("\n").split(';')
        cabe = busca[0].strip("\n")
    with open (nomeArq, 'w', encoding='utf-8') as arquivo:
        #!Para reescrever o arquivo certinho
        arquivo.write(cabe)
        for item in dic:
            linha = ""
            cont = 0
            for coluna in cabecalho:
                if cont == 0:
                    linha += "\n"
                linha += item[coluna]
                #testar se náo esta na ultima
                if cont < (len(cabecalho) - 1):
                    linha += ";"
                cont += 1
            arquivo.write(linha)
        #!Adicionando o novo cadastro
        novoDado=""
        cont = 0
        for dado in range(len(dados)):
            if cont == 0:
                novoDado += (f"\n{str(id)};")
            novoDado += dados[dado]
            if cont < (len(dados) - 1):
                novoDado += ";"
            cont += 1
        arquivo.write(novoDado)
    return lerDados(nomeArq)
#print(cadastraDado(["Fazendo meu filme 1: A estreia de Fani","Paula Pimenta","2008","1","Editora Gutenberg","Literatura Infantojuvenil","Romance","ativo"],"livros/livros.txt"))

def livroEmprestado(User: str, Livro: str):
    dic = lerDados("emprestimos/emprestimos.txt")
    estado = False
    for emprestimo in dic:
        if emprestimo["idUser"] == User and emprestimo["idLivro"] == Livro:
            if emprestimo["estado"] == "emprestado":
                estado = True
                break
        elif emprestimo["idLivro"] == Livro and emprestimo["estado"] == "emprestado":
            estado = True
            break
    return estado
#print(livroEmprestado("2","1"))

def idExiste(nomeArq: str, id):
    """
    Está função pede o nome do arquivo.txt como string e um id numérico para
    falar se este id existe ou não no arquivo.txt
    """
    dic = lerDados(nomeArq)
    estado = False
    for dado in range(len(dic)):
        if dic[dado]["id"] == str(id):
            estado = True
    return estado
#print(idExiste("livros/livros.txt","7"))

"""
Uma função para registrar os empréstimos
"""
def emprestimo(idUser: int, idLivro: int):
    """
    Está função pede o id do usuário e do livro e realiza o cadastro dos dois
    em emprestimos/emprestimos.txt usando livros/livros.txt e users/users.txt
    como fontes de dados
    """
    if not isinstance(idLivro, int) or not isinstance(idUser, int):
        raise TypeError("idLivro e idUser devem ser inteiros.")
    if not idExiste("livros/livros.txt", idLivro):
        raise LivroInvalidoError("O código do livro está errado.")
    if not idExiste("users/users.txt", idUser):
        raise UsuarioInvalidoError("O código do usuário está errado.")
    dic = lerDados("emprestimos/emprestimos.txt")
    livros = lerDados("livros/livros.txt")
    #users = lerDados("users/users.txt")
    livroExiste = idExiste("livros/livros.txt",idLivro)
    userExiste = idExiste("users/users.txt",idUser)
    #!verefica os id
    if livroExiste == True and userExiste == True:
        formato = "%d/%m/%Y %H:%M:%S"
        data_emprestimo = datetime.now()
        data_devolucao = data_emprestimo + timedelta(days = 30)
        emprestado = livroEmprestado(str(idUser),str(idLivro))
        if emprestado:
            raise LivroJaEmprestadoError("Este livro não foi devolvido ainda")
        else:
            with open ("emprestimos/emprestimos.txt", 'r', encoding='utf-8') as arquivo:
                    busca = arquivo.readlines()
                    cabecalho = busca[0].strip("\n").split(';')
                    cabe = busca[0].strip("\n")
            with open ("emprestimos/emprestimos.txt", 'w', encoding='utf-8') as arquivo:
                #!Para reescrever o arquivo certinho
                arquivo.write(cabe)
                for item in dic:
                    linha = ""
                    cont = 0
                    for coluna in cabecalho:
                        if cont == 0:
                            linha += "\n"
                        linha += item[coluna]
                            #testar se não esta na ultima
                        if cont < (len(cabecalho) - 1):
                            linha += ";"
                        cont += 1
                    arquivo.write(linha)
                arquivo.write(f"\n{idUser};{idLivro};{data_emprestimo.strftime(formato)};{data_devolucao.strftime(formato)};;emprestado")
            for livro in livros:
                if livro["id"] == str(idLivro):
                    return f"O livro {livro["titulo"]} foi emprestado com sucesso!"
#print(emprestimo(2,2))

"""
Uma função que devolve o livro em empréstimos
"""
def devolveLivro(idLivro: int, idUser: int):
    """
    Está função da status de devolvido para um livro emprestado em
    emprestimos/emprestimos.txt
    """
    if not isinstance(idLivro, int) or not isinstance(idUser, int):
        raise TypeError("idLivro e idUser devem ser inteiros.")
    if not idExiste("livros/livros.txt", idLivro):
        raise LivroInvalidoError("O código do livro está errado.")
    dic = lerDados("emprestimos/emprestimos.txt")
    livros = lerDados("livros/livros.txt")
    formato = "%d/%m/%Y %H:%M:%S"
    data_devolucao = datetime.now()
    encontrou = False
    for emprestimo in dic:
        if (emprestimo["idLivro"] == str(idLivro)
                and emprestimo["idUser"] == str(idUser)  #!conferir o usuário também
                and emprestimo["estado"] == "emprestado"):
            emprestimo["data devolução"] = data_devolucao.strftime(formato)
            emprestimo["estado"] = "devolvido"
            encontrou = True
            break
    if not encontrou:
        #!só diz "já devolvido" se não existir empréstimo ativo
        for emprestimo in dic:
            if (emprestimo["idLivro"] == str(idLivro)
                    and emprestimo["idUser"] == str(idUser)
                    and emprestimo["estado"] == "devolvido"):
                raise LivroJaDevolvidoError("Este livro já foi devolvido!")
        raise EmprestimoNaoEncontradoError("Não há empréstimo ativo deste livro para este usuário.")

    #!pegar o cabeçalho
    with open("emprestimos/emprestimos.txt", 'r', encoding='utf-8') as arquivo:
        busca = arquivo.readlines()
        cabecalho = busca[0].strip("\n").split(';')
        cabe = busca[0].strip("\n")
    with open("emprestimos/emprestimos.txt", 'w', encoding='utf-8') as arquivo:
        #!Para reescrever o arquivo certinho
        arquivo.write(cabe)
        for item in dic:
            linha = ""
            cont = 0
            for coluna in cabecalho:
                if cont == 0:
                    linha += "\n"
                linha += item[coluna]
                #testar se não esta na ultima
                if cont < (len(cabecalho) - 1):
                    linha += ";"
                cont += 1
            arquivo.write(linha)
    for livro in livros:
        if livro["id"] == str(idLivro):
            return f"O livro {livro["titulo"]} foi devolvido com sucesso!"
#print(devolveLivro(2,2))

def exibirUsuarios(dados: list[dict]) -> None:
    """
    Recebe uma lista de dicionários (gerada por lerDados)
    e imprime os registros formatados em uma tabela no terminal.
    """
    if not dados:
        print("Nenhum dado encontrado para exibir.")
        return
    # Obtém os nomes das colunas a partir das chaves do primeiro dicionário
    colunas = list(dados[0].keys())
    # Calcula a largura máxima de cada coluna (considerando cabeçalho e valores)
    larguras = {}
    for col in colunas:
        maior_valor = max((len(str(linha.get(col, ""))) for linha in dados), default=0)
        larguras[col] = max(len(col), maior_valor)
    # Monta linha separadora e cabeçalho
    separador = "+-" + "-+-".join("-" * larguras[col] for col in colunas) + "-+"
    cabecalho = "| " + " | ".join(f"{col:<{larguras[col]}}" for col in colunas) + " |"
    print(separador)
    print(cabecalho)
    print(separador)
    # Imprime cada linha de dados
    for linha in dados:
        valores = "| " + " | ".join(f"{str(linha.get(col, '')):<{larguras[col]}}" for col in colunas) + " |"
        print(valores)
    print(separador)

def exibirLivros(dados: list[dict]) -> None:
    if not dados:
        print("Nenhum livro encontrado.")
        return
    colunas = ["id", "titulo", "autor", "classificação", "gênero"]
    larguras = {}
    for col in colunas:
        maior_valor = max(
            (len(str(linha.get(col, "")).strip()) for linha in dados),
            default=0,
        )
        larguras[col] = max(len(col), maior_valor)
    separador = "+-" + "-+-".join("-" * larguras[col] for col in colunas) + "-+"
    cabecalho = "| " + " | ".join(f"{col:<{larguras[col]}}" for col in colunas) + " |"
    print(separador)
    print(cabecalho)
    print(separador)
    for linha in dados:
        valores = (
            "| "
            + " | ".join(
                f"{str(linha.get(col, '')).strip():<{larguras[col]}}"
                for col in colunas
            )
            + " |"
        )
        print(valores)
    print(separador)
#exibirLivros(lerDados("livros/livros.txt"))

def exibirEmprestimos(dados: list[dict]) -> None:
    if not dados:
        print("Nenhum empréstimo encontrado.")
        return

    colunas = ["idUser", "idLivro", "data empréstimo", "estado"]

    larguras = {}
    for col in colunas:
        maior_valor = max(
            (len(str(linha.get(col, "")).strip()) for linha in dados),
            default=0,
        )
        larguras[col] = max(len(col), maior_valor)

    separador = "+-" + "-+-".join("-" * larguras[col] for col in colunas) + "-+"
    cabecalho = "| " + " | ".join(f"{col:<{larguras[col]}}" for col in colunas) + " |"

    print(separador)
    print(cabecalho)
    print(separador)

    for linha in dados:
        valores = (
            "| "
            + " | ".join(
                f"{str(linha.get(col, '')).strip():<{larguras[col]}}"
                for col in colunas
            )
            + " |"
        )
        print(valores)

    print(separador)
#exibirEmprestimos(lerDados("emprestimos/emprestimos.txt"))

#!Funções dos relatórios
#!Busca o nome completo de um usuário pelo id
def buscarNomeUsuario(id):
    """
    Recebe o id de um usuário e devolve "nome sobrenome",
    consultando users/users.txt.
    """
    for user in lerDados("users/users.txt"):
        if user["id"] == str(id):
            return f"{user['nome']} {user['sobrenome']}"
    raise UsuarioInvalidoError(f"Usuário {id} não encontrado.")

#!Busca o título de um livro pelo id
def buscarTituloLivro(id):
    """
    Recebe o id de um livro e devolve o título,
    consultando livros/livros.txt.
    """
    for livro in lerDados("livros/livros.txt"):
        if livro["id"] == str(id):
            return livro["titulo"]
    raise LivroInvalidoError(f"Livro {id} não encontrado.")

#!Lista só os empréstimos que ainda não foram devolvidos
def emprestimosAtivos():
    """
    Devolve a lista de dicionários de emprestimos.txt
    cujo estado é "emprestado".
    """
    return [e for e in lerDados("emprestimos/emprestimos.txt")
            if e["estado"] == "emprestado"]

#!Monta o texto do relatório (ainda não grava nada)
def montarRelatorio():
    """
    Calcula os totais e devolve o relatório pronto como string.
    """
    totalLivros = len(lerDados("livros/livros.txt"))
    totalUsers = len(lerDados("users/users.txt"))
    ativos = emprestimosAtivos()
    # set evita contar o mesmo livro duas vezes
    qtdEmprestados = len({e["idLivro"] for e in ativos})
    disponiveis = totalLivros - qtdEmprestados

    linhas = [
        "===== RELATÓRIO DA BIBLIOTECA =====",
        f"Data de geração: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}",
        "",
        f"Livros cadastrados: {totalLivros}",
        f"Usuários cadastrados: {totalUsers}",
        f"Livros emprestados: {qtdEmprestados}",
        f"Livros disponíveis: {disponiveis}",
        "",
        "----- Livros emprestados por usuário -----",
    ]
    if not ativos:
        linhas.append("Nenhum livro emprestado no momento.")
    for e in ativos:
        titulo = buscarTituloLivro(e["idLivro"])
        nome = buscarNomeUsuario(e["idUser"])
        linhas.append(f"{titulo} -> {nome} (desde {e['data empréstimo']})")
    return "\n".join(linhas) + "\n"

#!Requisito 5.8: grava o relatório em relatorio.txt
def gerarRelatorio():
    """
    Gera o arquivo relatorio.txt e devolve a mensagem de confirmação.
    """
    try:
        texto = montarRelatorio()
    except FileNotFoundError:
        raise ArquivoInvalidoError("Algum arquivo de dados não foi encontrado.")
    with open("relatorio.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(texto)
    return "Relatório gerado com sucesso em relatorio.txt!"
#print(gerarRelatorio())

def confereLetra(dado: str):
    """
    Está função recebe um dado e confere se ele é alfabético ou não.
    """
    corrige = dado.replace(" ", "").lower()
    if corrige.isalpha():
        return True
    raise DadoInvalidoError("Os dados deste campo são alfabéticos.")
#print(confereLetra("João 123"))

def confereNum(dado: str):
    """
    Está função recebe um dado e confere se ele é numérico ou não.
    """
    if dado.isdigit():
        return True
    raise DadoInvalidoError("Os dados deste campo são numéricos.")
#print(confereNum("12 3"))

def confereEmail(email: str):
    if not email or " "in email or ";" in email:
        raise DadoInvalidoError("O email precisa ter o padrão: (exemplo@email.com)")
    if email.count("@") != 1:
        raise EmailInvalidoError("O email precisa ter o padrão: (exemplo@email.com)")
    nome, dom = email.split("@")
    if not nome or not dom or "." not in dom or dom.startswith(".") or nome.startswith(".") or dom.endswith("."):
        raise EmailInvalidoError("Verifique a formatação do email (exemplo@email.com)")
    return True
#print(confereEmail("anaemailcom"))