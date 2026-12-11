"""Gera uma base FICTÍCIA de pedidos para estudo. Nenhum dado é real."""
import csv
import random
from datetime import date, timedelta

random.seed(42)  # garante que a base gerada seja sempre a mesma

MOTIVOS = ["Documento de identificação", "Comprovante de posse do imóvel",
           "Documentos societários", "Alvará ou habite-se"]

with open("pedidos.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["id", "data_entrada", "tipo_cliente", "status",
                       "motivo_reprovacao", "dias_analise"])
    for numero in range(1, 601):
        entrada = date(2026, 1, 1) + timedelta(days=random.randrange(181))
        tipo = random.choices(["PF", "PJ"], weights=[7, 3])[0]
        reprovado = random.random() < (0.22 if tipo == "PF" else 0.35)
        motivo = ""
        if reprovado:
            pesos = [30, 45, 0, 25] if tipo == "PF" else [15, 25, 40, 20]
            motivo = random.choices(MOTIVOS, weights=pesos)[0]
        dias = random.randint(1, 4) if tipo == "PF" else random.randint(2, 7)
        escritor.writerow([numero, entrada.isoformat(), tipo,
                           "Reprovado" if reprovado else "Aprovado", motivo, dias])
