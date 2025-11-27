import sqlite3
import csv
import os

ARQUIVO_DB = "monitor.db"
ARQUIVO_CSV = "medidas.csv"
ARQUIVO_PROCESSADO = "medidas_processadas.csv"

def enviar_dados_para_banco():
    if not os.path.exists(ARQUIVO_CSV):
        print(f"Arquivo {ARQUIVO_CSV} não existe.")
        return

    with open(ARQUIVO_CSV, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        linhas = list(reader)

    if len(linhas) <= 1:
        print("Nenhum dado para enviar.")
        return

    cabecalho = linhas[0]
    dados = linhas[1:]

    conn = sqlite3.connect(ARQUIVO_DB)
    cursor = conn.cursor()

    for linha in dados:
        hostname, timestamp, cpu, ram = linha
        cursor.execute("""
            INSERT INTO medidas (hostname, timestamp, cpu_percent, ram_percent)
            VALUES (?, ?, ?, ?)
        """, (hostname, timestamp, float(cpu), float(ram)))

    conn.commit()
    conn.close()

    print(f"{len(dados)} registros enviados para o banco.")

    with open(ARQUIVO_PROCESSADO, mode="a", newline="", encoding="utf-8") as f_out:
        writer = csv.writer(f_out)
        if os.path.getsize(ARQUIVO_PROCESSADO) == 0:
            writer.writerow(cabecalho)
        writer.writerows(dados)

    with open(ARQUIVO_CSV, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(cabecalho)

    print("CSV foi limpo e está pronto para novas coletas.")

if __name__ == "__main__":
    enviar_dados_para_banco()
