#instalar driver do SQL pip install mysql-connector-python
# CRUD CREATE READ UPDATE DELETE
#no sql o texto precisa estar "entre aspas duplas"
import mysql.connector

conexao = mysql.connector.connect(
    host='localhost', #link do banco local host por ser local
    user='root', #usuario
    password='N@davert10', #senha do banco
    database='bdpython',
)

cursor = conexao.cursor()

#CRUD
#conexao.commit() #editando o banco de dados
#resultado = cursor.fetchall() #ler o banco de dados
#AI (AUTOO INCREMET) coloca id sozinho na tabela

#C (CREATE)
"""
nome_produto = "chocolate"
valor = 15
comando = f'INSERT INTO vendas (nome_produto, valor) VALUES ("{nome_produto}", {valor})'
cursor.execute(comando)
conexao.commit()
"""
#R (READ)
"""
comando = f'SELECT * FROM vendas'
cursor.execute(comando)
resultado = cursor.fetchall()
print(resultado)
"""

#U (UPDATE)
"""
nome_produto = "todynho"
valor = 5
comando = f'UPDATE vendas SET valor = {valor} WHERE nome_produto = "{nome_produto}"'
cursor.execute(comando)
conexao.commit()
"""

#D (DELETE)
nome_produto = "todynho"
comando = f'DELETE FROM vendas WHERE nome_produto = "{nome_produto}"'
cursor.execute(comando)
conexao.commit()

cursor.close()
conexao.close()