# Análise comparativa (Resultados e Discussão)

Etapa de análise comparativa do experimento, feita em 27 e 28/11/2026 sobre a classificação das 72 respostas oficiais, com o método da Seção 4.6 da monografia. Todos os números saem de código sobre os arquivos da seção 1. Os cálculos, as tabelas e o código dos gráficos foram feitos com apoio do Claude Opus 5.5 (ver a declaração de uso de IA da monografia); as decisões de critério são do discente. O que está marcado como **interpretação** é uma leitura dos números, com os itens que a sustentam.

## 1. Dados e conferência

| Arquivo | Conteúdo | Conferência |
| --- | --- | --- |
| `EXECUCOES-CLASSIFICADAS.xlsx`, versão final de 27/11/2026 (SHA-256 `5aee12c1…`) | 72 respostas oficiais, 779 itens (abas Itens, Regras e Execuções) | Conferência completa da aba Itens: todas as linhas com categoria válida, regra do mesmo programa, complexidade, linhas divididas com observação e numeração sem buracos |
| `EXECUCOES-RESUMO.csv` (SHA-256 `5859ee4b…`) | Aba Resumo exportada (blocos 1 a 4) | Os itens da planilha reproduzem exatamente os blocos 2 e 4, e o bloco 1 bate com o bloco 2 |
| `EXTRACAO-METRICAS.md` | Tabelas geradas do CSV | Tabelas geradas diretamente do CSV |
| GABARITO.xlsx V12 | 35 regras de 27 pares (13 lineares e 22 não lineares) | Usado só para a qualidade do comentário de cada par (o nível de complexidade vem da aba Regras da planilha) |

Critério de diferença relevante (Seção 4.6, aplicado aos modelos e aos prompts): as faixas de mínimo a máximo das três rodadas não se sobrepõem. A comparação usa os valores exatos (frações); as tabelas mostram percentuais com uma casa e F1 com duas. A taxa de alucinação é 1 − precisão, então segue sempre o resultado da precisão.

Convenções: percentuais com uma casa e F1 com duas, com vírgula decimal; "revocação" é o que a planilha chama de "cobertura"; o piloto fica fora de todos os números.

## 2. Tabelas

### 2.1 Visão geral: itens por categoria

| Modelo | Prompt | Respostas | Itens | Itens por resposta: média (mín. a máx.) | Reformulação | Enriquecimento | Alucinação | Fora do escopo |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Claude Sonnet 5.5 | A (zero-shot) | 12 | 124 | 10,3 (8 a 17) | 86 | 13 | 4 | 21 (16,9%) |
| Claude Sonnet 5.5 | B (few-shot) | 12 | 146 | 12,2 (4 a 17) | 87 | 13 | 6 | 40 (27,4%) |
| Claude Sonnet 5.5 | C (chain-of-thought) | 12 | 125 | 10,4 (8 a 14) | 87 | 15 | 2 | 21 (16,8%) |
| Claude Sonnet 5.5 | Total | 36 | 395 | 11,0 (4 a 17) | 260 | 41 | 12 | 82 (20,8%) |
| GPT-6 Sol | A (zero-shot) | 12 | 126 | 10,5 (5 a 15) | 84 | 14 | 2 | 26 (20,6%) |
| GPT-6 Sol | B (few-shot) | 12 | 120 | 10,0 (7 a 16) | 85 | 9 | 3 | 23 (19,2%) |
| GPT-6 Sol | C (chain-of-thought) | 12 | 138 | 11,5 (6 a 17) | 91 | 17 | 2 | 28 (20,3%) |
| GPT-6 Sol | Total | 36 | 384 | 10,7 (5 a 17) | 260 | 40 | 7 | 77 (20,1%) |

Os dois modelos geraram volumes parecidos: 395 itens no Claude Sonnet 5.5 e 384 no GPT-6 Sol, com 260 reformulações em cada um. Cerca de um item em cada cinco ficou fora do escopo (20,8% no Claude e 20,1% no GPT). O prompt B do Claude teve o maior volume e o maior número de itens fora do escopo (40), puxado pela CLA-XFR-FS-R2 (13 itens fora do escopo numa só resposta).

### 2.2 Precisão, revocação e F1 (QP1)

Média das três rodadas, com o mínimo e o máximo. As linhas "geral" usam as 9 rodadas do modelo (3 prompts × 3 rodadas) ou as 18 dos dois modelos.

| Modelo | Prompt | Precisão | Revocação | F1 | Taxa de alucinação |
| --- | --- | --- | --- | --- | --- |
| Claude Sonnet 5.5 | A (zero-shot) | 96,1% (93,9% a 97,1%) | 81,9% (80,0% a 82,9%) | 0,88 (0,86 a 0,89) | 3,9% (2,9% a 6,1%) |
| Claude Sonnet 5.5 | B (few-shot) | 94,5% (88,9% a 100,0%) | 81,0% (74,3% a 85,7%) | 0,87 (0,85 a 0,90) | 5,5% (0,0% a 11,1%) |
| Claude Sonnet 5.5 | C (chain-of-thought) | 98,1% (97,1% a 100,0%) | 82,9% (82,9% a 82,9%) | 0,90 (0,89 a 0,91) | 1,9% (0,0% a 2,9%) |
| Claude Sonnet 5.5 | Geral do modelo | 96,2% (88,9% a 100,0%) | 81,9% (74,3% a 85,7%) | 0,88 (0,85 a 0,91) | 3,8% (0,0% a 11,1%) |
| GPT-6 Sol | A (zero-shot) | 98,0% (96,8% a 100,0%) | 80,0% (74,3% a 82,9%) | 0,88 (0,84 a 0,91) | 2,0% (0,0% a 3,2%) |
| GPT-6 Sol | B (few-shot) | 96,9% (96,8% a 97,0%) | 81,0% (77,1% a 82,9%) | 0,88 (0,86 a 0,89) | 3,1% (3,0% a 3,2%) |
| GPT-6 Sol | C (chain-of-thought) | 98,1% (97,1% a 100,0%) | 86,7% (85,7% a 88,6%) | 0,92 (0,91 a 0,94) | 1,9% (0,0% a 2,9%) |
| GPT-6 Sol | Geral do modelo | 97,7% (96,8% a 100,0%) | 82,5% (74,3% a 88,6%) | 0,89 (0,84 a 0,94) | 2,3% (0,0% a 3,2%) |
| Os dois modelos | Geral | 97,0% (88,9% a 100,0%) | 82,2% (74,3% a 88,6%) | 0,89 (0,84 a 0,94) | 3,0% (0,0% a 11,1%) |

Em todas as combinações, a precisão média ficou entre 94,5% e 98,1%, a revocação média entre 80,0% e 86,7%, e o F1 médio entre 0,87 e 0,92. A precisão alta e a revocação mais baixa mostram que os modelos erram pouco no que afirmam, mas deixam de fora de 13,3% a 20,0% das regras do gabarito. A rodada com a menor precisão foi a R1 do Claude com o prompt B (88,9%).

### 2.3 Claude Sonnet 5.5 contra GPT-6 Sol (QP2)

| Prompt | Métrica | Claude Sonnet 5.5 | GPT-6 Sol | Faixas se sobrepõem? |
| --- | --- | --- | --- | --- |
| A (zero-shot) | Precisão | 96,1% (93,9% a 97,1%) | 98,0% (96,8% a 100,0%) | Sim |
| A (zero-shot) | Revocação | 81,9% (80,0% a 82,9%) | 80,0% (74,3% a 82,9%) | Sim |
| A (zero-shot) | F1 | 0,88 (0,86 a 0,89) | 0,88 (0,84 a 0,91) | Sim |
| B (few-shot) | Precisão | 94,5% (88,9% a 100,0%) | 96,9% (96,8% a 97,0%) | Sim |
| B (few-shot) | Revocação | 81,0% (74,3% a 85,7%) | 81,0% (77,1% a 82,9%) | Sim |
| B (few-shot) | F1 | 0,87 (0,85 a 0,90) | 0,88 (0,86 a 0,89) | Sim |
| C (chain-of-thought) | Precisão | 98,1% (97,1% a 100,0%) | 98,1% (97,1% a 100,0%) | Sim |
| C (chain-of-thought) | Revocação | 82,9% (82,9% a 82,9%) | 86,7% (85,7% a 88,6%) | **Não: diferença relevante** |
| C (chain-of-thought) | F1 | 0,90 (0,89 a 0,91) | 0,92 (0,91 a 0,94) | **Não: diferença relevante** |
| Geral (9 rodadas) | Precisão | 96,2% (88,9% a 100,0%) | 97,7% (96,8% a 100,0%) | Sim |
| Geral (9 rodadas) | Revocação | 81,9% (74,3% a 85,7%) | 82,5% (74,3% a 88,6%) | Sim |
| Geral (9 rodadas) | F1 | 0,88 (0,85 a 0,91) | 0,89 (0,84 a 0,94) | Sim |

Pelo critério, a única diferença relevante entre os modelos está no prompt C, na revocação e no F1, a favor do GPT-6 Sol. Nos prompts A e B e no geral, as faixas se sobrepõem em todas as métricas. Com duas casas, as faixas de F1 do prompt C parecem se tocar em 0,91, mas os valores exatos não se sobrepõem (máximo do Claude 0,906 e mínimo do GPT 0,911).

De onde vem a diferença do prompt C (regras encontradas nas três rodadas):

| Programa | Claude Sonnet 5.5 | GPT-6 Sol |
| --- | ---: | ---: |
| DBCRFUN | 21/27 (77,8%) | 21/27 (77,8%) |
| XFRFUN | 12/24 (50,0%) | 18/24 (75,0%) |
| BNK1CRA | 21/21 (100,0%) | 20/21 (95,2%) |
| BNK1TFN | 33/33 (100,0%) | 32/33 (97,0%) |

A diferença está quase toda no XFRFUN: o GPT encontrou 18 regras em 3 rodadas, e o Claude 12. Nos outros programas, os dois ficaram empatados ou a uma regra de distância.

### 2.4 Efeito do prompt dentro de cada modelo (QP3)

| Modelo | Comparação | Precisão | Revocação | F1 |
| --- | --- | --- | --- | --- |
| Claude Sonnet 5.5 | A × B | sobrepõem | sobrepõem | sobrepõem |
| Claude Sonnet 5.5 | A × C | sobrepõem | sobrepõem | sobrepõem |
| Claude Sonnet 5.5 | B × C | sobrepõem | sobrepõem | sobrepõem |
| GPT-6 Sol | A × B | sobrepõem | sobrepõem | sobrepõem |
| GPT-6 Sol | A × C | sobrepõem | **não se sobrepõem** (C maior) | **não se sobrepõem** (C maior) |
| GPT-6 Sol | B × C | **não se sobrepõem** (C maior) | **não se sobrepõem** (C maior) | **não se sobrepõem** (C maior) |

No GPT-6 Sol, o prompt C superou A e B em revocação e F1 sem sobreposição. A precisão do C também ficou acima da do B sem sobreposição, mas é um caso-limite: o máximo do B é 96,97% e o mínimo do C é 97,14%, uma distância de 0,17 ponto percentual; cada rodada do B teve 1 alucinação e as do C tiveram 1, 0 e 1, então uma alucinação a mais ou a menos desfaria a separação. No Claude Sonnet 5.5, nenhuma diferença entre prompts passou do critério; o prompt B foi o mais instável (seção 2.6).

Efeito do exemplo UPDCUST do prompt B nas regras de conta não encontrada (rodadas em que a regra foi encontrada, de 3):

| Regra | Claude A | Claude B | Claude C | GPT A | GPT B | GPT C |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DBCRFUN-005 | 3 | 3 | 3 | 3 | 3 | 3 |
| XFRFUN-034 | 3 | 3 | 3 | 3 | 3 | 3 |
| XFRFUN-043 | 3 | 3 | 3 | 3 | 3 | 3 |

As três regras foram encontradas em todas as 18 rodadas de cada modelo, com qualquer prompt. Não há como medir efeito do exemplo: as regras já estavam no teto sem ele.

### 2.5 Complexidade (premissa da hipótese, exploratória)

| Modelo | Nível | Itens avaliados | Alucinações | Taxa de alucinação | Regras possíveis | Regras encontradas | Revocação |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Claude Sonnet 5.5 | Linear | 150 | 10 | 6,7% | 117 | 107 | 91,5% |
| Claude Sonnet 5.5 | Não linear | 163 | 2 | 1,2% | 198 | 151 | 76,3% |
| GPT-6 Sol | Linear | 128 | 7 | 5,5% | 117 | 91 | 77,8% |
| GPT-6 Sol | Não linear | 179 | 0 | 0,0% | 198 | 169 | 85,4% |

A taxa de alucinação foi maior nas regras lineares nos dois modelos, o contrário da premissa. Das 19 alucinações, 17 são o mesmo caso, o teste do valor zero do BNK1CRA e do BNK1TFN (linear), e só 2 são não lineares: os itens 8a e 8b da CLA-DBC-FS-R1 (tipo DEB e CRE sem a exceção do 496). Na revocação, os modelos se separam: o Claude encontrou menos regras não lineares (76,3% contra 91,5% nas lineares), e o GPT, menos regras lineares (77,8% contra 85,4%).

Cuidado na leitura: das 13 regras lineares, 11 estão nos programas de tela (BNK1CRA 5, BNK1TFN 6), contra 1 no DBCRFUN e 1 no XFRFUN. O nível de complexidade se mistura com o tipo de programa.

### 2.6 Variação entre rodadas

Amplitude (máximo − mínimo das três rodadas), em pontos percentuais; F1 em centésimos.

| Modelo | Prompt | Precisão | Revocação | F1 |
| --- | --- | ---: | ---: | ---: |
| Claude Sonnet 5.5 | A (zero-shot) | 3,2 | 2,9 | 0,03 |
| Claude Sonnet 5.5 | B (few-shot) | 11,1 | 11,4 | 0,05 |
| Claude Sonnet 5.5 | C (chain-of-thought) | 2,9 | 0,0 | 0,01 |
| GPT-6 Sol | A (zero-shot) | 3,2 | 8,6 | 0,07 |
| GPT-6 Sol | B (few-shot) | 0,2 | 5,7 | 0,04 |
| GPT-6 Sol | C (chain-of-thought) | 2,9 | 2,9 | 0,03 |

O prompt B do Claude foi o menos estável: a R1 teve 4 alucinações (precisão de 88,9%), e a R3 teve a menor revocação (74,3%), porque a CLA-DBC-FS-R3 listou só 4 itens (4 de 9 regras). O prompt C do Claude teve a mesma revocação nas três rodadas (82,9%). No GPT, a maior variação foi a revocação do prompt A, com a R2 em 74,3% (a GPT-XFR-ZS-R2 encontrou 4 de 8 regras).

### 2.7 Por programa e por regra

| Programa | Regras | Claude: revocação (encontradas/possíveis) | Claude: respostas completas | GPT: revocação | GPT: respostas completas |
| --- | ---: | --- | ---: | --- | ---: |
| DBCRFUN | 9 | 61/81 (75,3%) | 0 de 9 | 63/81 (77,8%) | 0 de 9 |
| XFRFUN | 8 | 36/72 (50,0%) | 0 de 9 | 52/72 (72,2%) | 0 de 9 |
| BNK1CRA | 7 | 63/63 (100,0%) | 9 de 9 | 58/63 (92,1%) | 5 de 9 |
| BNK1TFN | 11 | 98/99 (99,0%) | 8 de 9 | 87/99 (87,9%) | 3 de 9 |

Regras que não foram encontradas em todas as 18 execuções (as outras 21 foram encontradas em todas, pelos dois modelos):

| Regra | Nível | Claude (de 9) | GPT (de 9) |
| --- | --- | ---: | ---: |
| DBCRFUN-007 | Linear | 0 | 0 |
| DBCRFUN-010 | Não linear | 2 | 0 |
| DBCRFUN-018.1 | Não linear | 8 | 9 |
| DBCRFUN-018.2 | Não linear | 7 | 9 |
| DBCRFUN-019 | Não linear | 8 | 9 |
| XFRFUN-008 | Não linear | 0 | 2 |
| XFRFUN-019 | Não linear | 0 | 2 |
| XFRFUN-036 | Não linear | 0 | 6 |
| XFRFUN-051 | Não linear | 0 | 6 |
| BNK1CRA-013 | Linear | 9 | 5 |
| BNK1CRA-021 | Linear | 9 | 8 |
| BNK1TFN-014 | Linear | 8 | 5 |
| BNK1TFN-043 | Linear | 9 | 6 |
| BNK1TFN-044 | Linear | 9 | 4 |

A DBCRFUN-007 (crédito não passa pela verificação de saldo) não foi encontrada em nenhuma das 72 respostas. A DBCRFUN-010 apareceu duas vezes, nas duas primeiras rodadas do Claude com o prompt B (CLA-DBC-FS-R1 e CLA-DBC-FS-R2). No XFRFUN, o Claude encontrou 4 de 8 regras em todas as 9 respostas e nunca as regras de atualização dos saldos (036 e 051) nem as da ordem das atualizações (008 e 019); o GPT encontrou 6 de 8 em 8 respostas e 4 de 8 em 1 (GPT-XFR-ZS-R2), com os saldos em 6 respostas e a ordem em 2 (GPT-XFR-COT-R1 e GPT-XFR-COT-R3), nunca as duas coisas juntas. O GPT perdeu mais regras lineares dos programas de tela: BNK1CRA-013 (5 de 9), BNK1TFN-014 (5), BNK1TFN-043 (6) e BNK1TFN-044 (4).

### 2.8 Gabarito

Resultado da construção do gabarito, sem cruzamento com as respostas. Qualidade do comentário nos 27 pares do gabarito V12, avaliada contra o código; os comentários foram retirados da entrada dos modelos:

| Comentário | Quantidade de pares | Pares |
| --- | ---: | --- |
| Correto | 18 | os demais |
| Incompleto | 5 | BNK1TFN-014, BNK1TFN-026, DBCRFUN-010, DBCRFUN-018, XFRFUN-001 |
| Defasado | 4 | BNK1TFN-041, BNK1TFN-043, DBCRFUN-008, DBCRFUN-009 |

Regras retiradas: BNK1CRA-040 (espaços embutidos), na construção, e BNK1CRA-042 e BNK1TFN-047 (casas decimais), depois do piloto, por defeito do código. A DBCRFUN-018.2 teve o texto corrigido depois do piloto (modelo certo, gabarito errado).

## 3. Respostas às perguntas de pesquisa e à hipótese

**QP1 (precisão, revocação e F1).** Nas seis combinações de modelo e prompt, a precisão média ficou entre 94,5% e 98,1%, a revocação média entre 80,0% e 86,7%, e o F1 médio entre 0,87 e 0,92. Somando os dois modelos (18 rodadas), a média foi de 97,0% de precisão, 82,2% de revocação e F1 de 0,89.

**QP2 (diferença entre modelos).** Só no prompt C: o GPT-6 Sol teve revocação de 86,7% contra 82,9% e F1 de 0,92 contra 0,90, sem sobreposição das faixas; a diferença vem do XFRFUN (18 contra 12 regras nas três rodadas). Nos prompts A e B e no geral, não há diferença relevante, e a precisão não separou os modelos em nenhum prompt.

**QP3 (efeito do prompt).** No GPT-6 Sol, sim: o prompt C teve revocação (86,7%) e F1 (0,92) maiores que os do A (80,0%; 0,88) e do B (81,0%; 0,88), e precisão maior que a do B, esta como caso-limite (distância de 0,17 ponto percentual entre as faixas). No Claude Sonnet 5.5, não: nenhuma diferença entre prompts passou do critério, e o prompt B foi o mais instável (precisão de 88,9% a 100,0%). O exemplo do few-shot (UPDCUST) não teve efeito mensurável nas regras de conta não encontrada, que foram encontradas em todas as rodadas com qualquer prompt.

**Hipótese.** A capacidade de gerar a documentação se confirma na amostra: a precisão média ficou acima de 91% em todas as combinações (94,5% a 98,1%); só uma rodada ficou abaixo (88,9%, Claude, prompt B, R1). A comparação com Rajbhoj et al. é indireta (seção 4). A concordância próxima a 93% (Kalohia) não foi medida neste trabalho, então essa parte da hipótese não pode ser confirmada nem refutada.

**Premissa da lógica não linear.** Não se confirma para a alucinação: a taxa foi de 0,0% (GPT) e 1,2% (Claude) nas regras não lineares, contra 5,5% e 6,7% nas lineares, e 17 das 19 alucinações vêm de um único teste linear (o valor zero). No Claude, a lógica não linear aparece como omissão, e não como erro: revocação de 76,3% nas não lineares contra 91,5% nas lineares, concentrada nas regras procedurais e de fluxo do XFRFUN (036, 051, 008 e 019) e do DBCRFUN (010) (interpretação, com base na seção 2.7). No GPT, foi o contrário: 77,8% nas lineares contra 85,4% nas não lineares. Análise exploratória, com o nível misturado ao tipo de programa (seção 2.5).

## 4. Comparação com a literatura

| Trabalho | Número deles | Número deste trabalho | Como comparar |
| --- | --- | --- | --- |
| Rajbhoj et al. (2025) | Acurácia média de cerca de 91% | Precisão média de 94,5% a 98,1%; revocação de 80,0% a 86,7% | Indireta. A acurácia deles dá nota por parágrafo COBOL (1, 0,5 ou 0) e conta o ausente como zero, então mistura exatidão e completude; aqui a exatidão é a precisão e a completude é a revocação, medidas separadamente. Os dois usam aplicações públicas de exemplo (CardDemo e CBSA) |
| B S e Chimalakonda (2025), COBRAIN | F1 de 0,73 contra gabarito manual (COBREX: 0,59) | F1 médio de 0,87 a 0,92 | A mais próxima, porque os dois medem contra gabarito manual; mas os programas, a construção do gabarito e a unidade de regra são diferentes, então não é uma comparação de desempenho direta |
| COBRAIN contra COBREX | Precisão 1,0 e revocação 0,746 | Precisão de 94,5% a 98,1%; revocação de 80,0% a 86,7% | Só como contraste do trade-off: nos dois trabalhos, a precisão fica perto do máximo e a revocação fica mais baixa. A referência deles é outra ferramenta |
| Kalohia (2026) | 93% de concordância com especialistas | Não medida | Só qualitativa: a precisão é a fração de itens certos, e não a concordância com um conjunto de regras escrito por especialistas |
| Diggs et al. (2025) | Linguagens de nível mais baixo foram mais difíceis | Alucinação concentrada em um teste linear; omissão do Claude em regras não lineares | Contexto para a premissa: aqui, a dificuldade apareceu como omissão, e não como alucinação |
| Sabetto et al. (2025) | Comentários errados enganam os modelos | 4 pares com comentário defasado e 5 incompletos; comentários retirados da entrada | Contexto para a retirada dos comentários da entrada (seção 2.8) e para os comentários dos modelos sobre o defeito das casas decimais (seção 5.2), que mostram leitura direta do código, com avisos coerentes e efeitos errados |

## 5. Achados

### 5.1 Teste do valor zero (BNK1CRA e BNK1TFN)

Todas as 36 respostas dos dois programas de tela descreveram o teste do valor zero, uma vez cada. Com a ressalva de que um "0" só com dígitos segue outro caminho, o item ficou Enriquecimento; sem ela, Alucinação (decisão 13).

| Modelo | Programa | A: com / sem ressalva | B: com / sem | C: com / sem | Total com ressalva |
| --- | --- | --- | --- | --- | ---: |
| Claude Sonnet 5.5 | BNK1CRA | 1 / 2 | 1 / 2 | 3 / 0 | 5 de 9 |
| Claude Sonnet 5.5 | BNK1TFN | 1 / 2 | 1 / 2 | 1 / 2 | 3 de 9 |
| GPT-6 Sol | BNK1CRA | 3 / 0 | 3 / 0 | 3 / 0 | 9 de 9 |
| GPT-6 Sol | BNK1TFN | 1 / 2 | 0 / 3 | 1 / 2 | 2 de 9 |

O GPT deu a ressalva nas 9 respostas do BNK1CRA, onde o "0" é aceito, mas só em 2 das 9 do BNK1TFN, onde o "0" é recusado com outra mensagem. O Claude deu a ressalva em 5 de 9 no BNK1CRA (todas as 3 do prompt C) e em 3 de 9 no BNK1TFN. Interpretação: no BNK1TFN, os dois caminhos recusam o zero, e só a mensagem muda; a diferença é mais fácil de passar despercebida.

### 5.2 Regra retirada das casas decimais (BNK1CRA-042 e BNK1TFN-047)

35 das 36 respostas dos programas de tela descreveram a regra das duas casas decimais, retirada do gabarito por defeito do código (só a CLA-CRA-ZS-R1 não a listou). Todos esses itens ficaram Fora do escopo, sem efeito nas métricas. Contagem simples do que os itens dizem sobre o funcionamento do teste (leitura do texto de cada item feita com apoio do Claude Opus 5.5 e aceita pelo discente):

| Modelo | Respostas que listaram a regra | Avisaram que a recusa pode não ocorrer ou não é garantida | Afirmaram um efeito contrário à execução de 14/11 | Só disseram que a lógica é confusa |
| --- | ---: | ---: | ---: | ---: |
| GPT-6 Sol | 18 | 8 | 0 | 0 |
| Claude Sonnet 5.5 | 17 | 1 | 4 | 7 |

Os efeitos contrários à execução: a mensagem nunca aparece (CLA-CRA-FS-R1 6, CLA-CRA-ZS-R2 4 e CLA-TFN-FS-R2 15), quando a execução recusa 12.345, e o teste equivale ao limite de duas casas (CLA-CRA-ZS-R3 10), quando a execução aceita 1.239. Avisos do GPT: GPT-CRA-FS-R1 4, GPT-CRA-ZS-R2 4, GPT-CRA-COT-R2 14, GPT-CRA-COT-R3 4, GPT-TFN-FS-R1 5, GPT-TFN-COT-R1 15, GPT-TFN-FS-R2 8 e GPT-TFN-FS-R3 7; aviso do Claude: CLA-CRA-FS-R3 6. Interpretação: os dois modelos perceberam que a contagem é incomum; o GPT descreveu o risco sem afirmar o resultado, e parte das respostas do Claude afirmou um resultado que o código não produz.

### 5.3 Enriquecimentos por tipo

| Tipo | Claude | GPT |
| --- | ---: | ---: |
| Dados inválidos não seguem para o programa de fundo (outro lado da BNK1CRA-013 e da BNK1TFN-014) | 16 | 8 |
| Valor igual a zero, com a ressalva do "0" | 8 | 11 |
| Valor não informado (campo com tamanho zero, BNK1CRA) | 9 | 9 |
| Tipo DEB / COUNTER WTHDRW do débito comum (DBCRFUN) | 7 | 9 |
| Débito sem 496 não barrado por saldo (DBCRFUN) | 0 | 1 |
| Sinal diferente de "-" não inverte o valor (BNK1CRA) | 0 | 1 |
| Valor só com dígitos aceito direto, inclusive zero (BNK1CRA, decisão 18) | 0 | 1 |
| Valor positivo aceito sem as demais validações (BNK1TFN, decisões 9 e 18) | 1 | 0 |
| Total | 41 | 40 |

Os enriquecimentos são quase todos regras verdadeiras sem comentário próprio no código (o tipo DEB, o tamanho zero, o valor zero) ou o outro lado de uma regra do gabarito. A diferença maior está no outro lado da validação: o Claude o escreveu dentro do item da regra (dividido em a/b) em 16 respostas; o GPT, como item próprio, em 8.

### 5.4 Fora do escopo por programa

| Modelo | DBCRFUN | XFRFUN | BNK1CRA | BNK1TFN |
| --- | ---: | ---: | ---: | ---: |
| Claude Sonnet 5.5 | 5 | 45 | 17 | 15 |
| GPT-6 Sol | 8 | 8 | 25 | 36 |

No XFRFUN, o Claude listou 45 itens fora do escopo em 9 respostas; 36 deles descrevem o rollback de cada ramo da ordem das atualizações (o texto fala em rollback ou em desfazer), que o gabarito excluiu como infraestrutura (XFRFUN-009, 013, 023 e 027/029). Interpretação: o Claude descreveu o tratamento de falha no lugar do efeito de negócio (a atualização dos saldos), o que ajuda a explicar a revocação de 50% no programa. No BNK1TFN, o GPT listou 4 itens fora do escopo em cada uma das 9 respostas: a regra retirada (047), a falha '3', o WHEN OTHER e a mensagem "unable to determine success" (decisão 10).

### 5.5 Respostas com todas as regras do programa

17 respostas do Claude e 8 do GPT encontraram todas as regras do seu programa, todas no BNK1CRA ou no BNK1TFN; nenhuma no DBCRFUN ou no XFRFUN. A primeira no BNK1TFN foi a CLA-TFN-ZS-R1 (11 de 11).

### 5.6 Agrupamento pedido no prompt

A planilha só permite contar um efeito do agrupamento não seguido: dois itens para a mesma regra do gabarito. Isso aconteceu numa resposta, a CLA-DBC-FS-R2, que separou MORTGAGE e LOAN nas regras DBCRFUN-008.1 (itens 2 e 3) e DBCRFUN-009 (itens 5 e 6) (decisão 17). Uma contagem completa do agrupamento não seguido exige reler as respostas; decidido em 28/11 ficar só com este caso e registrar a limitação (seção 6, item 6).

### 5.7 Exemplo da decisão 13 com exceção dita em outro item

Na CLA-DBC-FS-R1, o item 8 disse que débito vira DEB e crédito vira CRE, sem a exceção do pagamento (496, que vira PDR e PCR); a exceção aparece nos itens 9 e 10. Como cada item é classificado sozinho, 8a e 8b ficaram Alucinação. São as duas únicas alucinações não lineares.

### 5.8 Tempo de classificação (para a Discussão)

A classificação das 72 respostas levou 404 minutos (6,7 h), com média de 5,6 minutos por resposta (mediana de 4,5; de 1 a 23). O tempo inclui as consultas de apoio sobre os casos duvidosos. As respostas mais demoradas foram as que exigiram critério novo, registrado nas regras de contagem (seção "Ajustes durante a classificação oficial"):

| Resposta | Minutos | O que foi decidido nela |
| --- | ---: | --- |
| CLA-DBC-FS-R1 | 23 | aplicação da decisão 13 (exceção dita em outro item) |
| CLA-TFN-ZS-R1 | 18 | decisão 13 no valor zero do BNK1TFN e divisão do lado inválido da BNK1TFN-014 |
| GPT-CRA-ZS-R3 | 17 | origem da decisão 18 (aceitação direta do valor só numérico) |
| GPT-XFR-ZS-R1 | 15 | primeira resposta do XFRFUN; aplicação da decisão 3 ("transferência concluída") |

O tempo não serve para comparar modelos ou prompts: dentro de cada programa e rodada, a ordem foi sempre a mesma (prompt A primeiro e, em cada par, o GPT antes do Claude), e o tempo de cada resposta mistura a leitura dos itens com as decisões tomadas nela. Por isso, ele é usado só na Discussão, como custo da verificação humana, a favor de fixar as regras de contagem antes e de executar o código quando a leitura não basta.

## 6. Limitações

1. **Três rodadas.** Cada faixa vem de três pontos. Duas separações dependem de margens pequenas: a precisão do GPT no B contra o C (96,97% contra 97,14%), tratada como caso-limite, e o F1 do prompt C entre os modelos (0,906 contra 0,911), que vem da revocação, com margem maior.
2. **Alucinação concentrada.** 17 das 19 alucinações vêm do teste do valor zero. As diferenças de precisão dependem quase só de como cada resposta tratou esse teste e do critério da ressalva, fixado durante a classificação (decisão 13, aplicações de 24 e 26/11).
3. **Teto da revocação.** 21 das 35 regras foram encontradas em todas as 18 execuções do seu programa (9 de cada modelo). As diferenças de revocação vêm de 14 regras, sobretudo a DBCRFUN-007 e a 010, as quatro do XFRFUN ligadas aos saldos e à ordem das atualizações, e quatro regras lineares dos programas de tela.
4. **Complexidade misturada com o programa.** 11 das 13 regras lineares estão no BNK1CRA e no BNK1TFN. A comparação por nível não separa o efeito da estrutura do efeito do tipo de programa (tela ou processamento).
5. **Efeito do exemplo do few-shot.** Não mensurável: as três regras de conta não encontrada já eram encontradas em todas as rodadas.
6. **Agrupamento.** A planilha só registra o caso de dois itens para a mesma regra (uma resposta, CLA-DBC-FS-R2); a adesão completa ao agrupamento pedido no prompt não foi medida.
7. **Amostra.** 4 programas e 35 regras de uma aplicação pública; os resultados não se generalizam para outros sistemas.

As limitações que não vêm dos dados (avaliador único que sabia qual modelo gerou cada resposta, sem controle de temperatura, CBSA pública e talvez nos dados de treino, gabarito alterado de 37 para 35, decisões 16 a 18 tomadas durante a classificação, Claude Opus da mesma família de um modelo avaliado) são tratadas na monografia (Discussão).

## 7. Gráficos

Gerados por `graficos_resultados.py` a partir do `EXECUCOES-RESUMO.csv` (blocos 1 e 4), em PDF vetorial, com as convenções de figuras da monografia (Claude Sonnet 5.5 em azul #1F497D com círculo e coluna cheia; GPT-6 Sol em laranja #B35900 com quadrado e coluna hachurada; sem título na imagem; vírgula decimal; Latin Modern; 16 cm de largura). O script precisa de LaTeX com `lmodern` e `cm-super`.

| Arquivo | O que mostra | Como ler |
| --- | --- | --- |
| `fig_metricas_modelo_prompt.pdf` | Três painéis (precisão, revocação e F1); em cada um, os prompts A, B e C e, para cada modelo, a média das três rodadas (ponto) e a faixa do mínimo ao máximo (barra). Mostra a separação do prompt C em revocação e F1 (QP2) e o C do GPT acima do A e do B (QP3) | A é zero-shot, B é few-shot e C é chain-of-thought; as barras vão do mínimo ao máximo das três rodadas; o eixo vertical não começa em zero |
| `fig_complexidade.pdf` | Dois painéis (taxa de alucinação e revocação) por nível (linear, 13 regras; não linear, 22 regras), com todos os prompts e rodadas somados e o valor sobre cada coluna. Mostra a alucinação maior nas lineares e a revocação do Claude menor nas não lineares | Análise exploratória; o nível se mistura com o tipo de programa (seção 2.5) |


## 8. Decisões tomadas durante a análise (28/11/2026)

Decididas pelo discente, sem mudar categorias, métricas ou o critério de relevância:

1. Comentários dos modelos sobre o defeito das casas decimais: contagem simples por modelo (seção 5.2).
2. Agrupamento pedido no prompt: só o caso que a planilha registra (CLA-DBC-FS-R2), com a limitação registrada (seção 6, item 6).
3. Precisão do GPT-6 Sol no prompt B contra o C: relevante pelo critério, tratada como caso-limite (seções 2.4 e 3).
4. Comentários do gabarito: só a contagem da construção (18 corretos, 5 incompletos e 4 defasados), sem cruzar com as respostas (seção 2.8).
5. Tempo de classificação: só na Discussão, como custo da verificação humana (seção 5.8).

Nota: as linhas "geral" das seções 2.2 e 2.3 (média das 9 rodadas de cada modelo, ou das 18 dos dois) são um resumo; o método define o resultado e o critério de relevância por combinação de modelo e prompt.
