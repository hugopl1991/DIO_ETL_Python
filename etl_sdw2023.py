# ============================================
# Santander Dev Week 2023 - ETL com Python
# Projeto SEM uso de OpenAI / APIs externas
# ============================================

import os
import json
import pandas as pd

# ============================================
# EXTRACT
# ============================================

# Diretório onde o script está localizado
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Caminho absoluto do CSV
csv_path = os.path.join(BASE_DIR, "SDW2025.csv")

# Leitura dos dados
df = pd.read_csv(csv_path)

# Converte para lista de dicionários
users = df.to_dict(orient="records")

# Garante a estrutura esperada
for user in users:
    user["news"] = []

print("✔ EXTRACT concluído com sucesso")

# ============================================
# TRANSFORM (Simulação de IA)
# ============================================

def generate_marketing_message(user):
    """
    Simula a geração de uma mensagem de marketing
    sobre a importância dos investimentos.
    """
    return (
        f"{user['name']}, investir é essencial para garantir "
        "um futuro financeiro mais seguro e estável."
    )

# Aplica a transformação
for user in users:
    message = generate_marketing_message(user)
    user["news"].append({
        "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "description": message
    })

print("✔ TRANSFORM concluído com sucesso (simulação de IA)")

# ============================================
# LOAD
# ============================================

# Caminho do arquivo de saída
output_path = os.path.join(BASE_DIR, "resultado_etl.json")

# Salva o resultado final
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(users, f, ensure_ascii=False, indent=2)

print("✔ LOAD concluído com sucesso")
print("📁 Arquivo gerado:", output_path)