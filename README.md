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

## Resultados

As médias gerais por modelo, considerando os três prompts e as três rodadas, foram:

| Modelo | Precisão | Revocação | F1 | Taxa de alucinação |
|---|---:|---:|---:|---:|
| Claude Sonnet 5.5 | 96,2% | 81,9% | 0,88 | 3,8% |
| GPT-6 Sol | 97,7% | 82,5% | 0,89 | 2,3% |

Os modelos apresentaram alta precisão, mas omitiram parte das regras do gabarito.
Nessas médias gerais, as faixas de mínimo a máximo dos dois modelos se sobrepõem.
Pelo critério da Seção 3.6, a única diferença relevante entre os modelos ocorreu
no prompt C (chain-of-thought): revocação de 86,7% do GPT-6 Sol contra 82,9% do
Claude Sonnet 5.5, e F1 de 0,92 contra 0,90.
A análise por estratégia e por complexidade está no [Capítulo 4 da monografia](MONOGRAFIA/TCC.pdf).

## Estrutura

| Pasta | Conteúdo |
|---|---|
| [`DATASET/ORIGINAL`](DATASET/ORIGINAL/) | Código da CBSA, sem alterações |
| [`DATASET/EXPERIMENTO`](DATASET/EXPERIMENTO/) | Arquivos de trabalho: teste dos prompts, piloto e experimento completo, com os prints das conversas |
| [`PROCESSOS`](PROCESSOS/) | Artefatos de cada passo do método, um passo por pasta (1 a 9) |
| [`MONOGRAFIA`](MONOGRAFIA/) | PDF do trabalho |
| [`CRONOLOGIA.md`](CRONOLOGIA.md) | Datas de cada etapa e das decisões (citado na Seção 3.6) |

Os documentos datados até 30/11/2026, como as regras de contagem e a análise
comparativa, citam a numeração anterior da monografia, em que o Método era o
Capítulo 4 e os Resultados, o Capítulo 5 (ver [`CRONOLOGIA.md`](CRONOLOGIA.md), 08/12/2026).
Esses documentos também tratam a hipótese na forma anterior à defesa, com uma única hipótese, que reunia a precisão próxima de 91% e a concordância próxima de 93% com especialistas, e uma premissa sobre a lógica não linear. Na versão final, elas passaram a ser a H1 e a H2, e a concordância com especialistas saiu da hipótese (ver [`CRONOLOGIA.md`](CRONOLOGIA.md), 17/12/2026).

## Origem do código

CICS Banking Sample Application (CBSA), da IBM.

- Repositório: [ijmitch/cics-banking-sample-application-cbsa](https://github.com/ijmitch/cics-banking-sample-application-cbsa)
- Commit: `e22475691524ef72a92ee77f7040233e098ab1b9` (27/09/2023)
- Pasta usada: `src/base`

## Onde encontrar os principais artefatos

- [Gabarito final (35 regras)](PROCESSOS/7-AVALIACAO-SEMANTICA/PLANILHAS/GABARITO.xlsx).
- [Prompts utilizados](PROCESSOS/3-PROMPTS/).
- [Respostas e evidências das 72 conversas](DATASET/EXPERIMENTO/COMPLETO/).
- [Planilha classificada](PROCESSOS/7-AVALIACAO-SEMANTICA/PLANILHAS/EXECUCOES/DEPOIS/EXECUCOES-CLASSIFICADAS.xlsx).
- [Métricas](PROCESSOS/8-EXTRACAO-METRICAS/) e [análise comparativa](PROCESSOS/9-ANALISE-COMPARATIVA/).

## Reprodução do experimento

Os scripts utilizam Python 3. Para gerar planilhas e gráficos, instale as dependências:

```bash
python -m pip install openpyxl matplotlib
```

Os gráficos também exigem LaTeX com os pacotes `lmodern` e `cm-super`.
As instruções de cada etapa estão em [PROCESSOS](PROCESSOS/).
A geração das respostas ocorreu nas interfaces de conversa dos modelos, e a
classificação dos itens foi manual. Não há um script único que execute todo o experimento.

## Uso de IA

O uso de ferramentas de IA no trabalho está descrito na declaração da monografia.

## Licença

Eclipse Public License 2.0 (arquivo `LICENSE`).
