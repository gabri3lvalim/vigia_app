#  O Vigia - Monitoramento de Servidores

> Sistema de monitoramento de infraestrutura em tempo real com dashboard web e persistência de dados.

![Status](https://img.shields.io/badge/Status-Concluído-green)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-blue)

##  Sobre o Projeto
Desenvolvido para resolver o problema de falta de visibilidade em servidores locais. "O Vigia" coleta métricas vitais (CPU, RAM, Disco), exibe em um dashboard interativo e armazena histórico para auditoria futura.

##  Tecnologias Utilizadas
* **Python**: Lógica de coleta de dados (`psutil`).
* **Streamlit**: Interface gráfica web reativa.
* **PostgreSQL**: Banco de dados relacional para histórico.
* **Pandas**: Manipulação e análise de dados para gráficos.

##  Screenshots
*![alt text](Screenshot_1.png)

##  Como Rodar
1. Clone o repositório.
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt