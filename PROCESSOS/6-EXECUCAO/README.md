# 6. Execução

As 72 conversas do experimento: 2 modelos × 3 prompts × 4 programas × 3 rodadas,
feitas em 14 e 15/11/2026, cada uma num chat temporário (sem histórico). Os prints
estão em `DATASET/EXPERIMENTO/COMPLETO/EVIDENCIAS EXECUCAO`.

| Pasta | Conteúdo |
|---|---|
| `ETAPA 1/` | Entradas enviadas aos modelos e planilha de registro (a do piloto, já com o gabarito V12, com as linhas das 72 execuções em branco) |
| `ETAPA 2/` | Código limpo e respostas dos modelos (`RESPOSTAS-LLMS/<RODADA>/<MODELO>/<PROGRAMA>`) |
| `ETAPA 3/` | Planilha com as 72 execuções registradas (data e hora, modelo exibido, SHA-256 da entrada) e regras de contagem em vigor ao fim da execução, antes da classificação |

## Nome dos arquivos de resposta

`<MODELO>-<PROGRAMA>-<PROMPT>-R<RODADA>.md`

Exemplo: `GPT-XFR-COT-R3.md` = GPT-6 Sol, XFRFUN, chain-of-thought, 3ª rodada.

- Modelo: `CLA` (Claude Sonnet 5.5), `GPT` (GPT-6 Sol)
- Programa: `DBC` (DBCRFUN), `XFR` (XFRFUN), `CRA` (BNK1CRA), `TFN` (BNK1TFN)
- Prompt: `ZS` (A, zero-shot), `FS` (B, few-shot), `COT` (C, chain-of-thought)
