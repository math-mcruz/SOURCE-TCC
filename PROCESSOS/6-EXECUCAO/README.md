# 6. Execução

As 72 conversas do experimento: 2 modelos × 3 prompts × 4 programas × 3 rodadas,
feitas em 14 e 15/11/2026, cada uma num chat temporário (sem histórico). Os prints
estão em `DATASET/EXPERIMENTO/COMPLETO/EVIDENCIAS EXECUCAO`.

| Pasta | Conteúdo |
|---|---|
| `ETAPA 1/` | Entradas enviadas aos modelos e planilha de registro |
| `ETAPA 2/` | Código limpo, regras de contagem e respostas dos modelos (`RESPOSTAS-LLMS/<RODADA>/<MODELO>/<PROGRAMA>`) |
| `ETAPA 3/` | Planilha de execuções e regras de contagem ao fim da execução |

## Nome dos arquivos de resposta

`<MODELO>-<PROGRAMA>-<PROMPT>-R<RODADA>.md`

Exemplo: `GPT-XFR-COT-R3.md` = GPT-6 Sol, XFRFUN, chain-of-thought, 3ª rodada.

- Modelo: `CLA` (Claude Sonnet 5.5), `GPT` (GPT-6 Sol)
- Programa: `DBC` (DBCRFUN), `XFR` (XFRFUN), `CRA` (BNK1CRA), `TFN` (BNK1TFN)
- Prompt: `ZS` (A, zero-shot), `FS` (B, few-shot), `COT` (C, chain-of-thought)
