CREATE DATABASE vigia_db;

CREATE TABLE historico_servidor(
     id SERIAL PRIMARY KEY
	 data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	 cpu_uso DECIMAL(5,2),
	 disco_uso DECIMAL(5,2)
);