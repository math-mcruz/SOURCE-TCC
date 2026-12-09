# 7. Avaliação semântica

Classificação manual de cada item das respostas em relação ao gabarito final
(V12, 35 regras), segundo os critérios da Seção 3.6 da monografia. Foram 779
itens nas 72 respostas oficiais.

| Arquivo | Conteúdo |
|---|---|
| `PLANILHAS/GABARITO.xlsx` | Gabarito final (V12) |
| `PLANILHAS/EXECUCOES/ANTES/` | Planilha antes da classificação, com as 72 execuções registradas |
| `PLANILHAS/EXECUCOES/DEPOIS/` | Planilha com os itens classificados (aba Itens) e as métricas (aba Resumo) |
| `REGRAS/CONTAGEM/CONTAGEM-REGRAS.md` | Regras de contagem usadas na classificação, com as decisões 16 a 18 tomadas durante ela |
| `REGRAS/COMPLEXIDADE/COMPLEXIDADE-REGRAS.csv` | Complexidade de cada regra (13 lineares e 22 não lineares) |

## Como os itens são classificados

Cada item passa por três perguntas, nesta ordem: é regra de negócio? Está certo
pelo código? Está no gabarito com a mesma condição e a mesma consequência?

| Categoria | Significado |
|---|---|
| Fora do escopo | Item que não é regra de negócio (por exemplo, tratamento de falha técnica) |
| Alucinação | Regra que não corresponde ao comportamento do código |
| Reformulação | Regra certa pelo código e presente no gabarito com a mesma condição e a mesma consequência |
| Enriquecimento | Regra certa pelo código sem equivalente no gabarito: ausente dele, ou com condição ou consequência diferente |

Os itens fora do escopo não entram no cálculo das métricas. As instruções e
os casos especiais estão em [CONTAGEM-REGRAS.md](REGRAS/CONTAGEM/CONTAGEM-REGRAS.md).
A versão das regras de contagem anterior à classificação está em `6-EXECUCAO/ETAPA 3`.
