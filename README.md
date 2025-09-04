**CRUD com Python e MySQL**

Este projeto demonstra como realizar operações CRUD (Create, Read, Update e Delete) em um banco de dados MySQL utilizando o MySQL Connector for Python.

📌 Pré-requisitos

Antes de executar o código, certifique-se de ter instalado:

Python 3.x

MySQL rodando localmente ou em servidor

Biblioteca mysql-connector-python instalada

    pip install mysql-connector-python

⚙️ Configuração

No código, ajuste as credenciais de conexão conforme o seu ambiente:

    conexao = mysql.connector.connect(
        host='localhost',   # Servidor do banco de dados
        user='root',        # Usuário do MySQL
        password='sua_senha', # Senha do MySQL
        database='bdpython' # Nome do banco de dados
    )


⚠️ Importante: Troque sua_senha e bdpython pelos dados corretos do seu ambiente.

📖 Estrutura do Código

O script contém exemplos comentados para cada operação CRUD:

🔹 CREATE (Inserir dados)
  
    nome_produto = "chocolate"
    valor = 15
    comando = f'INSERT INTO vendas (nome_produto, valor) VALUES ("{nome_produto}", {valor})'
    cursor.execute(comando)
    conexao.commit()

🔹 READ (Ler dados)
    
    comando = 'SELECT * FROM vendas'
    cursor.execute(comando)
    resultado = cursor.fetchall()
    print(resultado)

🔹 UPDATE (Atualizar dados)
    
    nome_produto = "todynho"
    valor = 5
    comando = f'UPDATE vendas SET valor = {valor} WHERE nome_produto = "{nome_produto}"'
    cursor.execute(comando)
    conexao.commit()

🔹 DELETE (Excluir dados)
    
    nome_produto = "todynho"
    comando = f'DELETE FROM vendas WHERE nome_produto = "{nome_produto}"'
    cursor.execute(comando)
    conexao.commit()

✅ Boas Práticas

Sempre utilize conexao.commit() após comandos que alteram o banco (INSERT, UPDATE, DELETE).

Feche o cursor e a conexão ao final:

    cursor.close()
    conexao.close()


Evite concatenar strings diretamente em comandos SQL para não sofrer com SQL Injection. Prefira queries parametrizadas.

Exemplo seguro:

    comando = 'INSERT INTO vendas (nome_produto, valor) VALUES (%s, %s)'
    valores = ("chocolate", 15)
    cursor.execute(comando, valores)

🚀 Execução

Crie o banco de dados bdpython no MySQL.

Crie a tabela vendas com os campos necessários:

    CREATE TABLE vendas (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome_produto VARCHAR(100),
        valor DECIMAL(10,2)
    );


Execute o script Python e teste cada operação descomentando os blocos desejados.
