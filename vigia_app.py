import streamlit as st
import psutil
import time
import pandas as pd
import psycopg2


#CONFIGURAÇÃO DO BANCO
def salvar_no_banco(cpu, ram, disco):
    try:
        # Conecta no banco (Mude a senha aqui!)
        conexao = psycopg2.connect(
            host="localhost",
            database="vigia_db",
            user="postgres",
            password="admin" 
        )
        cursor = conexao.cursor()
        
        # Comando SQL para inserir os dados
        sql = """
            INSERT INTO historico_servidor (cpu_uso, memoria_uso, disco_uso)
            VALUES (%s, %s, %s)
        """
        cursor.execute(sql, (cpu, ram, disco))
        
        # Salva e fecha
        conexao.commit()
        cursor.close()
        conexao.close()
    except Exception as erro:
        print(f"Erro ao salvar no banco: {erro}")


# 1. Configuração da Página com streamlit(Título e Ícone)
st.set_page_config(
    page_title="O VIGIA - Monitoramento",
    page_icon="👁️",
    layout="wide"  # Usa a tela inteira
)

# 2. Título e Estilo
st.title(" O VIGIA - Monitoramento de Servidores")
st.markdown("---") # Linha divisória

# 3. Criando os 'Placeholders' (Espaços que vão mudar sozinhos)
# Criamos 3 colunas para os cartões de status
kpi1, kpi2, kpi3 = st.columns(3)

# Criamos espaço para o gráfico
st.markdown("### 📈 Histórico de Uso da CPU")
grafico_placeholder = st.empty()

# Criamos uma lista para guardar o histórico (para o gráfico)
historico_cpu = []

# 4. Loop Infinito de Atualização
# O Streamlit vai redesenhar a tela a cada passagem
while True:
    # Coleta os dados
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    disco = psutil.disk_usage('/').percent

    salvar_no_banco(cpu, ram, disco)

    # --- ATUALIZA OS CARTÕES (MÉTRICAS) ---
    # O parametro 'delta' mostra a seta vermelha ou verde se mudou
    # Mas aqui vou usar para mostrar se está PERIGOSO ou NORMAL
    
    with kpi1:
        st.metric(
            label="🧠 Uso de CPU",
            value=f"{cpu}%",
            delta="Crítico" if cpu > 80 else "Normal",
            delta_color="inverse" # Inverte (Vermelho se subir, Verde se baixar)
        )
        st.progress(cpu / 100) # Barra de progresso visual

    with kpi2:
        st.metric(
            label="💾 Memória RAM",
            value=f"{ram}%",
            delta="Crítico" if ram > 90 else "Normal",
            delta_color="inverse"
        )
        st.progress(ram / 100)

    with kpi3:
        st.metric(
            label="💿 Disco (C:)",
            value=f"{disco}%",
            delta="Cheio" if disco > 90 else "Livre",
            delta_color="inverse"
        )
        st.progress(disco / 100)

    # --- ATUALIZA O GRÁFICO ---
    historico_cpu.append(cpu)
    
    # Mantém apenas os últimos 50 segundos para o gráfico não ficar gigante
    if len(historico_cpu) > 50:
        historico_cpu.pop(0)

    # Desenha o gráfico de linha no espaço reservado
    grafico_placeholder.line_chart(historico_cpu)

    # Espera 1 segundo antes de atualizar
    time.sleep(1)