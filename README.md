# Porsche Sales Dashboard

Dashboard analítico de vendas Porsche construído a partir de uma planilha de
100 transações. O projeto cobre o pipeline completo: diagnóstico dos dados,
limpeza/padronização e a construção de uma dashboard interativa em HTML puro
(sem dependências externas), pensada para ser clara à primeira vista e
consistente em modo claro e escuro.

**[Abrir o dashboard](./dashboard.html)** — basta abrir o arquivo em qualquer navegador.

## Preview

| Modo claro | Modo escuro |
|---|---|
| ![preview claro](./assets/preview_light.png) | ![preview escuro](./assets/preview_dark.png) |

## O que o dashboard mostra

- **KPIs gerais**: receita total, ticket médio, taxa de entrega, taxa de
  cancelamento, quilometragem média na venda e número de vendedores ativos.
- **Receita por trimestre**: série temporal com apenas as vendas com data
  válida (24 registros da base original tinham datas inválidas e foram
  excluídas só desse gráfico — o restante do dashboard usa as 100 linhas).
- **Status de entrega**: barra empilhada com os 10 status originais
  agrupados em 3 grupos (Entregue / Em andamento / Cancelado), com o
  detalhamento de cada grupo abaixo.
- **Desempenho por linha de modelo**: tabela com unidades, receita, ticket
  médio e km médio por família (911, Taycan, Cayenne, Panamera, Macan,
  718 Boxster/Cayman).
- **Forma de pagamento, ranking de vendedores e ranking de estados**:
  gráficos de barra ordenados por volume/receita.

Todos os gráficos têm tooltip ao passar o mouse.

## Principais achados

- Receita total: **US$ 12,83M** em 100 unidades vendidas (ticket médio de
  US$ 128.278).
- Taxa de entrega concluída: **41%**; cancelamentos: **7%**; os demais 52%
  estão em algum estágio intermediário (pendente, em trânsito, aguardando
  retirada, etc.).
- O **911** é a linha mais forte em receita (US$ 4,27M, 23 unidades e o
  maior ticket médio, US$ 185,8k), seguido por Taycan e Cayenne.
- **Wire Transfer** é a forma de pagamento mais usada (26 vendas), seguida de
  cartão de crédito e financiamento.
- **California** e **Texas** concentram o maior volume de vendas entre os
  33 estados atendidos.

## Qualidade e limpeza dos dados

A planilha original já trazia colunas parcialmente tratadas (`*Sanitized`),
mas ainda apresentava problemas típicos de dados "sujos":

| Problema encontrado | Tratamento aplicado |
|---|---|
| Datas em formatos inconsistentes e algumas inválidas (`2024-02-30`, `April 31st, 2024`) | Mantidas como estavam nas colunas sanitizadas; as 24 datas inválidas foram excluídas apenas da série temporal |
| Nomes de vendedores com capitalização inconsistente (`kevin`, `AMANDA scott`) | Normalizados para Title Case |
| 39 modelos individuais sem agrupamento | Agrupados em 6 famílias/linhas de produto |
| 10 status de entrega distintos, difíceis de comparar de forma rápida | Agrupados em 3 buckets (bom / atenção / crítico) |

## Estrutura do projeto

```
porsche-sales-dashboard/
├── dashboard.html            # dashboard final, pronto para abrir
├── dashboard_template.html   # mesmo HTML, com placeholder __DATA_JSON__
├── requirements.txt
├── data/
│   ├── planilha_original.xlsx
│   ├── cleaned.csv           # dados após limpeza (clean_data.py)
│   └── data.json             # agregados usados pelo dashboard (build_data.py)
├── scripts/
│   ├── clean_data.py         # limpeza e padronização
│   ├── build_data.py         # cálculo dos KPIs e agregações
│   └── inject_data.py        # injeta data.json no template -> dashboard.html
└── assets/
    ├── preview_light.png
    └── preview_dark.png
```

## Como reproduzir

```bash
pip install -r requirements.txt
python scripts/clean_data.py    # gera data/cleaned.csv
python scripts/build_data.py    # gera data/data.json
python scripts/inject_data.py   # gera dashboard.html a partir do template
```

## Stack

- **Python / pandas** para limpeza e agregação dos dados.
- **HTML, CSS e JavaScript puro** (sem frameworks ou bibliotecas de gráficos)
  para a dashboard — um único arquivo autocontido, com tooltips, tema
  claro/escuro e paleta de cores validada para acessibilidade (contraste e
  daltonismo).

## Fonte dos dados

Planilha de vendas Porsche fornecida como exercício de limpeza de dados
(100 transações sintéticas), com colunas originais e colunas "sanitizadas"
lado a lado para fins didáticos.
