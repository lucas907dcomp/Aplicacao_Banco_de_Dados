import psycopg2
from psycopg2 import ExtrasCursor

# 1. Configuração da Conexão (Ajuste com seus dados locais)
def get_connection():
    return psycopg2.connect(
        dbname="apple_juice_comercial",
        user="postgres",
        password="SUA_SENHA_AQUI",
        host="localhost",
        port="5432"
    )

# ==========================================
# OPERAÇÕES DE PRODUTO (CRUD)
# ==========================================

def criar_produto(nome, preco, estoque, id_marca, id_categoria):
    conn = get_connection()
    cur = conn.cursor()
    try:
        query = """INSERT INTO Produto (nome, preco, quantidade_estoque, id_marca, id_categoria) 
                   VALUES (%s, %s, %s, %s, %s) RETURNING id_produto;"""
        cur.execute(query, (nome, preco, estoque, id_marca, id_categoria))
        id_gerado = cur.fetchone()[0]
        conn.commit()
        print(f"✅ Produto '{nome}' criado com sucesso! ID: {id_gerado}")
    except Exception as e:
        print(f"❌ Erro ao criar: {e}")
    finally:
        cur.close()
        conn.close()

def ler_produtos():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""SELECT p.id_produto, p.nome, p.preco, m.nome_marca 
                   FROM Produto p JOIN Marca m ON p.id_marca = m.id_marca;""")
    produtos = cur.fetchall()
    print("\n--- LISTA DE PRODUTOS ---")
    for p in produtos:
        print(f"ID: {p[0]} | Nome: {p[1]} | Preço: R${p[2]} | Marca: {p[3]}")
    cur.close()
    conn.close()

def atualizar_preco_produto(id_produto, novo_preco):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE Produto SET preco = %s WHERE id_produto = %s", (novo_preco, id_produto))
    conn.commit()
    if cur.rowcount > 0:
        print(f"✅ Preço do produto {id_produto} atualizado para R${novo_preco}")
    else:
        print("⚠️ Produto não encontrado.")
    cur.close()
    conn.close()

def deletar_produto(id_produto):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM Produto WHERE id_produto = %s", (id_produto,))
    conn.commit()
    print(f"🗑️ Produto {id_produto} removido.")
    cur.close()
    conn.close()

# ==========================================
# MENU DE INTERAÇÃO (Para o Vídeo)
# ==========================================

if __name__ == "__main__":
    while True:
        print("\n--- APPLE JUICE SIMULATOR - CRUD SYSTEM ---")
        print("1. Cadastrar Produto")
        print("2. Listar Produtos")
        print("3. Atualizar Preço")
        print("4. Deletar Produto")
        print("0. Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            nome = input("Nome: ")
            preco = float(input("Preço: "))
            estq = int(input("Estoque: "))
            marca = int(input("ID da Marca (veja no banco): "))
            cat = int(input("ID da Categoria (veja no banco): "))
            criar_produto(nome, preco, estq, marca, cat)
        elif opcao == '2':
            ler_produtos()
        elif opcao == '3':
            id_p = int(input("ID do Produto: "))
            valor = float(input("Novo Preço: "))
            atualizar_preco_produto(id_p, valor)
        elif opcao == '4':
            id_p = int(input("ID do Produto a deletar: "))
            deletar_produto(id_p)
        elif opcao == '0':
            break