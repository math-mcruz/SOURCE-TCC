# COMPLETO

Experimento final: 4 programas, 2 modelos, 3 prompts e 3 rodadas (72 conversas).

| Pasta | Conteúdo |
|---|---|
| `AMOSTRAGEM/` | Os quatro programas, copiados de `ORIGINAL` |
| `ETAPA 1/` | Remoção dos comentários: código limpo, comentários e linhas de depuração separados |
| `ETAPA 2/` | Entradas enviadas aos modelos (prompt + código limpo) |
| `ETAPA 3/` | Respostas dos modelos, por rodada, modelo e programa |
| `ETAPA 4/` | Classificação das respostas (detalhes abaixo) |
| `ETAPA 5/` | `AVALIACAO-METRICAS/`: métricas extraídas da planilha classificada; `ANALISE-COMPARATIVA/`: análise e gráficos |
| `EVIDENCIAS EXECUCAO/` | Prints das 72 conversas |

## ETAPA 4

| Pasta | Conteúdo |
|---|---|
| `PLANILHAS/ANTES/` | Planilha com as 72 execuções registradas, antes da classificação |
| `PLANILHAS/DESENVOLVIMENTO/` | Cópia salva no meio da classificação (54 das 72 respostas) |
| `PLANILHAS/FINAL/` | Planilha com todos os itens classificados |
| `REGRA/ANTES/` | Regras de contagem no início da classificação |
| `REGRA/DEPOIS/` | Regras de contagem ao fim, com as decisões 16 a 18 |

O gabarito usado (V12, 35 regras) está em
`PARCIAL/PILOTO/ETAPA 4/PLANILHAS/DEPOIS/GABARITO.xlsx` e em
`PROCESSOS/7-AVALIACAO-SEMANTICA/PLANILHAS/GABARITO.xlsx`.

## Nome dos arquivos de resposta

`<MODELO>-<PROGRAMA>-<PROMPT>-R<RODADA>.md`

Exemplo: `CLA-CRA-ZS-R1.md` = Claude, BNK1CRA, zero-shot, 1ª rodada.

- Modelo: `CLA` (Claude Sonnet 5.5), `GPT` (GPT-6 Sol)
- Programa: `DBC` (DBCRFUN), `XFR` (XFRFUN), `CRA` (BNK1CRA), `TFN` (BNK1TFN)
- Prompt: `ZS` (A, zero-shot), `FS` (B, few-shot), `COT` (C, chain-of-thought)
