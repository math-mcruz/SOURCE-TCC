# COMPLETO

Experimento final: 4 programas, 2 modelos, 3 prompts e 3 rodadas (72 conversas).

| Pasta | Conteúdo |
|---|---|
| `AMOSTRAGEM/` | Os quatro programas, copiados de `ORIGINAL` |
| `ETAPA 1/` | Remoção dos comentários: código limpo, comentários e linhas de depuração separados |
| `ETAPA 2/` | Entradas enviadas aos modelos (prompt + código limpo) |
| `ETAPA 3/` | Respostas dos modelos, por rodada, modelo e programa |
| `ETAPA 4/` | Planilha de classificação das respostas e regras de contagem |
| `ETAPA 5/` | Métricas extraídas da planilha classificada |
| `EVIDENCIAS EXECUCAO/` | Prints das 72 conversas |

## Nome dos arquivos de resposta

`<MODELO>-<PROGRAMA>-<PROMPT>-R<RODADA>.md`

Exemplo: `CLA-CRA-ZS-R1.md` = Claude, BNK1CRA, zero-shot, 1ª rodada.

- Modelo: `CLA` (Claude Sonnet 5.5), `GPT` (GPT-6 Sol)
- Programa: `DBC` (DBCRFUN), `XFR` (XFRFUN), `CRA` (BNK1CRA), `TFN` (BNK1TFN)
- Prompt: `ZS` (A, zero-shot), `FS` (B, few-shot), `COT` (C, chain-of-thought)
