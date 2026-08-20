"""
Injeta data/data.json no template dashboard_template.html, gerando o arquivo
final dashboard.html (HTML único, sem dependências externas).

Uso:
    python scripts/clean_data.py
    python scripts/build_data.py
    python scripts/inject_data.py
"""
import json

with open("data/data.json") as f:
    data = json.load(f)
data_json = json.dumps(data, ensure_ascii=False)

with open("dashboard_template.html", encoding="utf-8") as f:
    html = f.read()

assert "__DATA_JSON__" in html, "placeholder __DATA_JSON__ não encontrado no template"
html = html.replace("__DATA_JSON__", data_json)

with open("dashboard.html", "w", encoding="utf-8") as f:
    f.write(html)

print("OK — dashboard.html gerado a partir do template + data.json")
