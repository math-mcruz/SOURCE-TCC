# Avaliação de LLMs na redocumentação de regras de negócio em programas COBOL

Material do Trabalho de Conclusão de Curso em Ciência da Computação (FACOM/UFU).

- **Autor:** Matheus Martins da Cruz
- **Orientador:** Prof. Marcelo de Almeida Maia
- **Monografia:** [MONOGRAFIA/TCC.pdf](MONOGRAFIA/TCC.pdf)

## Resumo

Dois modelos de linguagem, Claude Sonnet 5.5 e GPT-6 Sol, receberam quatro
programas COBOL sem comentários e descreveram as regras de negócio de cada um.
As respostas foram comparadas com um gabarito de 35 regras, montado a partir dos
comentários do próprio código. Cada combinação de modelo e prompt (zero-shot,
few-shot e chain-of-thought) foi executada três vezes, num total de 72 conversas.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `DATASET/ORIGINAL` | Código da CBSA, sem alterações |
| `DATASET/EXPERIMENTO` | Arquivos de trabalho: teste dos prompts, piloto e experimento completo, com os prints das conversas |
| `PROCESSOS` | Artefatos de cada passo do método, um passo por pasta (1 a 9) |
| `MONOGRAFIA` | PDF do trabalho |

## Origem do código

CICS Banking Sample Application (CBSA), da IBM.

- Repositório: `ijmitch/cics-banking-sample-application-cbsa`
- Commit: `e22475691524ef72a92ee77f7040233e098ab1b9` (27/09/2023)
- Pasta usada: `src/base`

## Scripts

Os scripts são em Python 3. Os que geram planilhas precisam do openpyxl
(`pip install openpyxl`). Cada pasta explica o uso.

## Licença

Eclipse Public License 2.0 (arquivo `LICENSE`).
