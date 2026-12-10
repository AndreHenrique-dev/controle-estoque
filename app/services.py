from time import sleep
from app.database import connector
from mysql.connector import Error
from app.ui import title
from app.validators import is_float, is_int, max_len
from typing import Any

connection = connector()

products = [] #Lista com os produtos(dicionarios)

def mainMenu(): #Menu principal.
    """
        -> Mostra um menu com 5 opções.
    """
    print()
    title("MENU PRINCIPAL:")
    print("1 - Cadastrar produto\n2 - Listar produtos\n3 - Atualizar produto\n4 - Excluir produto\n5 - Sair")
    while True:
        mainMenu_option = (input("Digite sua opção: "))
        if mainMenu_option in ('1','2','3','4','5'):
            return mainMenu_option
        else:
            print("\nErro! Digite uma opção valida.\n")


def createProduct(): #Inserir novos produtos.
    try:
        cursor = None
        cursor = connection.cursor() #Criar cursor.
        print()
        title("CADASTRO DE PRODUTOS")

        code = max_len(input("CÓDIGO(5 digitos): "), 5)
        name = input("NOME: ")
        price = is_float(input("PREÇO: "))
        quant = is_int(input("ESTOQUE: "))
        param = (code,name,price,quant)
        sql = ("INSERT INTO estoque (codigo,nome,preco,quantidade) values (%s,%s,%s,%s)")

        cursor.execute(sql,param)
        connection.commit()

        print("\nProduto cadastrado com sucesso!")

    except Error as erro:
        print("Não foi possivel cadastrar o produto!")
        print(f"Erro > {erro}")
        connection.rollback()

    finally:
        if cursor:
            cursor.close()

def readProduct(): #Listar produtos.
    print()
    title("LISTANDO PRODUTOS")
    cursor = None
    try:
        cursor = connection.cursor(dictionary = True) #Criar cursor.

        sql = ('SELECT * FROM estoque') #Variavel com comando SQL.

        cursor.execute(sql) #Executando o comando no banco de dados.

        estoque = cursor.fetchall() #Recolhendo todos os dados do cursor.

        print(f"{'CÓDIGO':<7} {'NOME':<20} {'PREÇO':>8} {'ESTOQUE':>14}")
        print('-' * 53)

        for product in estoque:
            print(f"{product['codigo']:<7} {product['nome']:<20} {'R$':>5} {product['preco']:>6.2f} {product['quantidade']:>10}")
            sleep(0.4)
    except Error as erro:
        print("Não foi possível listar os produtos!")
        print(f"Erro > {erro}")
    finally:
        if cursor:
            cursor.close()
    
def updateProduct():
    cursor = None
    try:
        cursor = connection.cursor(dictionary=True)
        title("ATUALIZANDO PRODUTOS")

        old_code = max_len(input("PRODUTO(CÓDIGO): "), 5)

        param_Select = (old_code,)

        sql = "SELECT * FROM estoque WHERE codigo = %s"
        cursor.execute(sql, param_Select)

        old_product = cursor.fetchone()

        if old_product is None:
            print(f"Nenhum produto com o código {old_code} encontrado!")
            return

        code = max_len(input("NOVO CÓDIGO(5 digitos): "), 5)
        name = input("NOVO NOME: ")
        price = is_float(input("NOVO PREÇO: "))
        quant = is_int(input("NOVO ESTOQUE: "))

        param = (code, name, price, quant, old_code)

        old_product_data = (
            old_product['codigo'],
            old_product['nome'],
            old_product['preco'],
            old_product['quantidade']
        )

        if old_product_data == param[:-1]:
            print("Nenhuma alteração foi necessária")
            return

        sql = "UPDATE estoque SET codigo = %s, nome = %s, preco = %s, quantidade = %s WHERE codigo = %s"
            

        cursor.execute(sql, param)

        if cursor.rowcount > 0:
            connection.commit()
            print("\nProduto atualizado com sucesso!")
        else:
            print("\nNenhuma linha foi alterada.")

    except Error as erro:
        connection.rollback()
        print("Não foi possível atualizar o produto!")

        if erro.errno == 1062:
            print("Esse código já foi cadastrado!")

        print(f"Erro > {erro}")

    finally:
        if cursor:
            cursor.close()
        
def deleteProduct():
    cursor = None
    title("EXCLUINDO PRODUTO")
    try:
        cursor = connection.cursor()

        code = max_len(input("DIGITE O PRODUTO(CÓDIGO) A SER EXCLUIDO: "),5)
        param = (code,)

        sql = "SELECT codigo FROM estoque WHERE codigo = %s"
        cursor.execute(sql,param)

        product = cursor.fetchone()

        if product is None:
            print(f"Produto {code} não encontrado!")
            return

        while True:
            option = max_len(input(f"TEM CERTEZA QUE DESEJA EXCLUIR O PRODUTO {code}? [S/N]"),1).strip().upper()
            if option in ('S','N'):
                break
            else:
                print("Opção invalida! Digite S ou N.")

        if option == 'S':
            sql = "DELETE FROM estoque WHERE codigo = %s"
            cursor.execute(sql,param)
            connection.commit()
        else:
            return

        print(f"Produto {code} excluido!")
    except Error as erro:
        connection.rollback()
        print("Não foi possível excluir o produto!")
        print(f"Erro > {erro}")
    finally:
        if cursor:
            cursor.close()


