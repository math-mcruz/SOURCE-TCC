# PILOTO

Execução de teste com DBCRFUN e BNK1CRA, nos dois modelos e com os três prompts
(12 conversas, em 12/11/2026). Serviu para ajustar o gabarito e as regras de
contagem; os números do piloto não entram nos resultados.

| Pasta | Conteúdo |
|---|---|
| `AMOSTRAGEM/` | Os dois programas, copiados de `ORIGINAL` |
| `ETAPA 1/` | Remoção dos comentários: código limpo, comentários e linhas de depuração separados |
| `ETAPA 2/` | Entradas enviadas aos modelos (prompt + código limpo) |
| `ETAPA 3/` | Respostas dos modelos (`<MODELO>-<PROGRAMA>-<PROMPT>-P1.md`) |
| `ETAPA 4/` | Classificação (detalhes abaixo) |
| `EVIDENCIAS EXECUCAO/` | Prints das 12 conversas |

## ETAPA 4

| Arquivo | Conteúdo |
|---|---|
| `PLANILHAS/ANTES/` | Planilha do piloto e gabarito V11 (37 regras), antes dos ajustes |
| `PLANILHAS/DEPOIS/` | Planilha do piloto e gabarito V12 (35 regras), depois dos ajustes |
| `REGRAS-CONTAGEM-PILOTO.md` | Regras de contagem usadas no piloto |

Os ajustes feitos ao fim do piloto estão na seção "Ajustes após o piloto" de
`COMPLETO/ETAPA 4/REGRA/ANTES/CONTAGEM-REGRAS.md`.
