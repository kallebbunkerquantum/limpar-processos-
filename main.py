import csv
import json
from pathlib import Path

entrada = Path("data/processos_brutos.csv")
saida_csv = Path("output/processos_limpos.csv")
saida_json = Path("output/processos_limpos.json")

saida_csv.parent.mkdir(parents=True, exist_ok=True)

processos_vistos = set()
registros_limpos = []

with entrada.open("r", encoding="utf-8", newline="") as arquivo:
    for linha in csv.DictReader(arquivo):
        numero = " ".join(linha.get("numero", "").split()).upper()
        status = " ".join(linha.get("status", "").split()).title()
        responsavel = " ".join(linha.get("responsavel", "").split()).title()

        if not numero or numero in processos_vistos:
            continue

        processos_vistos.add(numero)
        registros_limpos.append({
            "numero": numero,
            "status": status,
            "responsavel": responsavel,
        })

with saida_csv.open("w", encoding="utf-8", newline="") as arquivo:
    colunas = ["numero", "status", "responsavel"]
    escritor = csv.DictWriter(arquivo, fieldnames=colunas)
    escritor.writeheader()
    escritor.writerows(registros_limpos)

with saida_json.open("w", encoding="utf-8") as arquivo:
    json.dump(registros_limpos, arquivo, ensure_ascii=False, indent=2)

print(f"Concluído! {len(registros_limpos)} processos salvos em {saida_csv} e {saida_json}.")
