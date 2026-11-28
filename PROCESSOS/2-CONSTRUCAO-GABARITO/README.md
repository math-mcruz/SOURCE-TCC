# 2. Construção do gabarito

O gabarito é a lista de regras de negócio usada como referência para avaliar as
respostas dos modelos. Foi montado a partir dos pares comentário-código dos quatro
programas, com revisão manual validada com o orientador (Seção 4.3 da monografia).

## Scripts (`SCRIPTS/`)

| Script | O que faz |
|---|---|
| `FASE 1/V1/monta_planilha.py` | Primeira versão do extrator de pares |
| `FASE 1/V2/monta_planilha.py` | Extrai os pares comentário-código e separa os que têm decisão (IF, EVALUATE, WHEN) ou tratamento de falha |
| `FASE 1/V2/migrar_revisao.py` | Copia a revisão manual de uma planilha antiga para uma nova, pelo ID do par |
| `FASE 2/gera_gabarito.py` | Gera a aba Gabarito, com uma linha por regra validada |

Ordem de uso: `monta_planilha.py` → revisão manual na planilha → `gera_gabarito.py`.
O `migrar_revisao.py` foi usado uma vez, na troca da V1 pela V2 do extrator.

Os scripts precisam do openpyxl e não alteram os arquivos de entrada: cada um
grava uma planilha nova.

## Planilhas (`PLANILHAS/`)

| Pasta | Conteúdo |
|---|---|
| `V1/`, `V2/` | Planilhas de revisão intermediárias |
| `V3 (FINAL)/` | Gabarito usado no piloto (versão V11, 37 regras) |

A versão final do gabarito (V12, 35 regras), revisada depois do piloto, está em
[7-AVALIACAO-SEMANTICA/PLANILHAS/GABARITO.xlsx](../7-AVALIACAO-SEMANTICA/PLANILHAS/GABARITO.xlsx).

## Execução

A partir da raiz do repositório, o comando abaixo gera uma nova planilha de candidatos:

```bash
python "PROCESSOS/2-CONSTRUCAO-GABARITO/SCRIPTS/FASE 1/V2/monta_planilha.py" --origem "DATASET/ORIGINAL/cobol_src" --saida candidatos.xlsx
```

Após revisar e preencher os candidatos na planilha, a aba Gabarito pode ser gerada com:

```bash
python "PROCESSOS/2-CONSTRUCAO-GABARITO/SCRIPTS/FASE 2/gera_gabarito.py" --entrada candidatos.xlsx --saida gabarito_revisado.xlsx
```

A revisão manual é indispensável. Os comandos não reproduzem, por si só, as decisões do gabarito final V12.
