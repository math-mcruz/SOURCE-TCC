# 8. Extração das métricas

Precisão, revocação, F1 e taxa de alucinação calculadas a partir da planilha
classificada. A planilha chama a revocação de "cobertura".

| Arquivo | Conteúdo |
|---|---|
| [`PLANILHA-CLASSIFICACAO/EXECUCOES-CLASSIFICADAS.xlsx`](PLANILHA-CLASSIFICACAO/EXECUCOES-CLASSIFICADAS.xlsx) | Planilha classificada (a mesma do passo 7); a aba Resumo calcula as métricas |
| [`METRICAS/EXECUCOES-RESUMO.csv`](METRICAS/EXECUCOES-RESUMO.csv) | Aba Resumo exportada em CSV |
| [`METRICAS/EXTRACAO-METRICAS.md`](METRICAS/EXTRACAO-METRICAS.md) | Descrição dos cálculos e resultados por modelo, prompt, rodada e complexidade |

## Cálculo

- **Precisão:** (reformulações + enriquecimentos) / (reformulações + enriquecimentos + alucinações).
- **Revocação:** regras distintas do gabarito encontradas / total de regras do gabarito.
- **F1:** 2 × precisão × revocação / (precisão + revocação).
- **Taxa de alucinação:** alucinações / (reformulações + enriquecimentos + alucinações).

Os itens fora do escopo não entram nos cálculos. Os resultados por combinação
de modelo e prompt correspondem à média das três rodadas, com o mínimo e o máximo.
Os números do piloto aparecem no Resumo, separados, e não entram nos resultados.
As [regras de contagem](../7-AVALIACAO-SEMANTICA/REGRAS/CONTAGEM/CONTAGEM-REGRAS.md)
detalham o tratamento de casos especiais.
