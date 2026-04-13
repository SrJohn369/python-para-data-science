import sqlite3

class Pessoa:
    def __init__(self, cpf, nome, data_nascimento, usa_oculos):
        self.cpf = cpf
        self.nome = nome
        self.data_nascimento = data_nascimento
        self.usa_oculos = usa_oculos


class Marca:
    def __init__(self, id, nome, sigla):
        self.id = id
        self.nome = nome
        self.sigla = sigla

    
class Carro:
    def __init__(self, placa, modelo, ano, marca):
        self.placa = placa
        self.modelo = modelo
        self.ano = ano
        self.marca = marca


pessoa = Pessoa(12345678900, 'João Silva', '1990-01-01', True)
pessoa2 = Pessoa(98765432100, 'Maria Souza', '1985-05-15', False)
pessoa3 = Pessoa(55555555555, 'Carlos Oliveira', '2000-12-31', True)  
marca = Marca(1, 'Toyota', 'TY')
marca2 = Marca(2, 'Honda', 'HN')
marca3 = Marca(3, 'Ford', 'FD')
carro = Carro('ABC1234', 'Corolla', 2020, marca)
carro2 = Carro('DEF5678', 'Camry', 2021, marca2)
carro3 = Carro('GHI9012', 'RAV4', 2022, marca3)

try:
    # Conectar ao banco de dados (ou criar se não existir)
    conn = sqlite3.connect('exemplo.db', detect_types=sqlite3.PARSE_DECLTYPES) # Habilitar o suporte a tipos de dados personalizados, como BOOLEAN
    # O comando PRAGMA é uma extensão do SQL exclusiva do SQLite, 
    # usada para ajustar certos comportamentos internos do banco de dados. 
    # Por padrão, o SQLite não aplica a verificação de restrições de chave estrangeira. 
    # Isso acontece por razões históricas, já que versões anteriores do SQLite não suportavam chaves estrangeiras.
    conn.execute('PRAGMA foreign_keys = ON;')  # Ativar suporte a chaves estrangeiras
    # Criar um cursor para executar comandos SQL
    cursor = conn.cursor()  
    # Executar um comando SQL para criar uma tabela
    cursor.execute(
    ''' CREATE TABLE IF NOT EXISTS Pessoa (
            cpf INTEGER NOT NULL,
            nome TEXT NOT NULL,
            nascimento DATE NOT NULL,
            oculos BOOLEAN NOT NULL,
            PRIMARY KEY (cpf)
        );'''
    )
    cursor.execute(
    ''' CREATE TABLE IF NOT EXISTS Marca (
            id INTEGER NOT NULL,
            nome TEXT NOT NULL,
            sigla CHARACTER(2) NOT NULL,
            PRIMARY KEY (id)
        );'''
    )
    cursor.execute(
    ''' CREATE TABLE IF NOT EXISTS Carro (
            placa TEXT NOT NULL,
            modelo TEXT NOT NULL,
            ano INTEGER NOT NULL,
            marca_id INTEGER NOT NULL,
            PRIMARY KEY (placa),
            FOREIGN KEY (marca_id) REFERENCES Marca(id)
        );'''
    )

    # Comando SQL para inserir dados na tabela Pessoa utilizando parâmetros para evitar SQL injection
    # comando = '''INSERT INTO Pessoa (cpf, nome, nascimento, oculos) VALUES (?, ?, ?, ?)'''
    # cursor.execute(comando, (pessoa.cpf, pessoa.nome, pessoa.data_nascimento, pessoa.usa_oculos))

    # Comando SQL para inserir dados na tabela Marca UTILIZANDO :arg argumentos nomeados
    # comando_marca = '''INSERT INTO Marca (id, nome, sigla) VALUES (:id, :nome, :sigla)'''
    # cursor.execute(comando_marca, {'id': 1, 'nome': 'Toyota', 'sigla': 'TY'})

    # Comando SQL para inserir dados na tabela Carro UTILIZANDO :arg argumentos nomeados
    comando_carro = '''INSERT INTO Carro (placa, modelo, ano, marca_id) VALUES (:placa, :modelo, :ano, :marca_id)'''
    # cursor.execute(comando_carro, vars(carro2))
    # cursor.execute(comando_carro, vars(carro3))

    # Funções conversoras
    def conv_bool(dado):
        return True if dado == 1 else False

    # Registro de conversores
    sqlite3.register_converter("BOOLEAN", conv_bool)

    # Definição dos comandos
    comando = '''SELECT * FROM Pessoa WHERE oculos=:usa_oculos;'''
    cursor.execute(comando, {"usa_oculos": True})

    # Recuperação dos registros
    registros = cursor.fetchall()
    for registro in registros:
        pessoa = Pessoa(*registro)
        print("cpf:", type(pessoa.cpf), pessoa.cpf)
        print("nome:", type(pessoa.nome), pessoa.nome)
        print("nascimento:", type(pessoa.data_nascimento), pessoa.data_nascimento)
        print("oculos:", type(pessoa.usa_oculos), pessoa.usa_oculos)

    # Definição dos comandos
    comando = '''SELECT * FROM Carro;'''
    cursor.execute(comando)

    # Recuperação dos registros
    reg_veiculos = cursor.fetchall()
    for reg_veiculo in reg_veiculos:
        veiculo = Carro(*reg_veiculo)
        print("Placa:", veiculo.placa, ", Marca:", veiculo.modelo, ", Ano:", veiculo.ano, ", Marca:", veiculo.marca)

    # Definição dos comandos 
    comando = ''' 
    SELECT Carro.placa, Carro.ano, Carro.modelo, Marca.nome 
    FROM Carro 
    JOIN Marca ON Marca.id = Carro.marca_id;'''
    cursor.execute(comando)

    # Recuperação dos registros
    reg_veiculos = cursor.fetchall()
    for reg_veiculo in reg_veiculos:
        veiculo = Carro(*reg_veiculo)
        print("Placa:", veiculo.placa, ", Marca:", veiculo.modelo, ", Ano:", veiculo.ano, ", Marca ID:", veiculo.marca)

    # Definição dos comandos
    comando = '''SELECT * FROM
                    Carro JOIN Marca ON Marca.id = Carro.marca_id;'''
    cursor.execute(comando)

    # Recuperação dos registros
    registros = cursor.fetchall()
    for registro in registros:
        print(registro)
        marca = Marca(*registro[4:7])
        veiculo = Carro(*registro[:3], marca)
        print("Placa:", veiculo.placa, ", Marca:", veiculo.marca.nome)


except conn.DatabaseError as e:
    print(f"Erro de banco de dados: {e}")
finally:
    if conn:
        conn.commit()  # Salvar as mudanças no banco de dados
        conn.close()   # Fechar a conexão com o banco de dados


# Se quisermos criar um banco de dados em memória, que será criado para toda execução do programa, 
# basta utilizar o comando 
# conexao = sqlite3.connect(':memory:').