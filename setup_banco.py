import psycopg2

print("🚑 Iniciando reparo do Banco de Dados...")

try:
    # 1. Conecta especificamente no banco 'vigia_db'
    # (Assim garantimos que a tabela vai para o lugar certo)
    conexao = psycopg2.connect(
        host="localhost",
        database="vigia_db",
        user="postgres",
        password="admin" # <--- COLOQUE SUA SENHA AQUI
    )
    cursor = conexao.cursor()

    # 2. Apaga a tabela errada se ela existir (para começar limpo)
    print("🧹 Limpando tentativas anteriores...")
    cursor.execute("DROP TABLE IF EXISTS historico_servidor;")

    # 3. Cria a tabela COM A COLUNA DE MEMÓRIA QUE FALTOU
    print("🏗️ Criando tabela correta...")
    sql_correto = """
    CREATE TABLE historico_servidor (
        id SERIAL PRIMARY KEY,
        data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        cpu_uso DECIMAL(5,2),
        memoria_uso DECIMAL(5,2),  -- Essa linha faltou no seu print!
        disco_uso DECIMAL(5,2)
    );
    """
    cursor.execute(sql_correto)
    conexao.commit()
    
    print("✅ SUCESSO! Tabela criada com as 3 colunas (CPU, RAM, Disco).")
    print("Pode rodar o 'vigia_app.py' agora!")

    cursor.close()
    conexao.close()

except Exception as e:
    print(f"❌ Erro: {e}")
    print("Dica: Verifique se a senha do banco está certa no código.")

input()