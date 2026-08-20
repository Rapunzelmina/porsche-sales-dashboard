"""
Limpeza e padronização dos dados de vendas Porsche.

A planilha original ("Sanitized") já trazia colunas parcialmente tratadas
(SaleDateSanitized, PorscheModelSanitized, ModelYearSanitized, SalesPriceSanitized,
VehicleMileageSanitized, PayMethodSanitized, CitySanitized, StateSanitized,
DeliveryStatusSanitized), mas ainda havia problemas a resolver:

- Nomes de vendedores com capitalização inconsistente ("kevin", "AMANDA scott").
- Datas inválidas (ex: "2024-02-30", "April 31st, 2024") marcadas como "INVALID".
- Modelos individuais que precisam ser agrupados por linha/família (911, 718,
  Cayenne, Macan, Panamera, Taycan) para permitir comparações de portfólio.
- Status de entrega com 10 valores distintos, agrupados em 3 buckets
  (good = Delivered, warning = em andamento, critical = Cancelled) para leitura
  rápida no dashboard.

Uso:
    python scripts/clean_data.py
Gera: data/cleaned.csv
"""
import pandas as pd

SRC = "data/planilha_original.xlsx"
OUT = "data/cleaned.csv"


def clean_name(s: str) -> str:
    s = str(s).strip()
    return " ".join(w.capitalize() for w in s.split())


def family(model: str) -> str:
    model = str(model)
    if model.startswith("718"):
        return "718 Boxster/Cayman"
    if model.startswith("911"):
        return "911"
    return model.split()[0]


def status_bucket(status: str) -> str:
    status = str(status)
    if status == "Delivered":
        return "good"
    if status == "Cancelled":
        return "critical"
    return "warning"


def main():
    df = pd.read_excel(SRC, sheet_name="Sanitized")

    df["salesperson_clean"] = df["salesperson"].apply(clean_name)
    df["family"] = df["PorscheModelSanitized"].apply(family)
    df["date_valid"] = df["SaleDateSanitized"] != "INVALID"
    df["date_parsed"] = pd.to_datetime(df["SaleDateSanitized"], errors="coerce")
    df["quarter"] = df["date_parsed"].dt.to_period("Q").astype(str)
    df["status_bucket"] = df["DeliveryStatusSanitized"].apply(status_bucket)

    df.to_csv(OUT, index=False)
    print(f"OK — {len(df)} linhas limpas gravadas em {OUT}")
    print(f"Datas inválidas excluídas apenas da série temporal: {(~df['date_valid']).sum()}")


if __name__ == "__main__":
    main()
