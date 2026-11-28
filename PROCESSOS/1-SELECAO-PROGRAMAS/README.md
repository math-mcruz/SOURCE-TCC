# 1. Seleção dos programas

`inventario_cbsa.py` gera um CSV com métricas de cada programa da CBSA: linhas,
comentários, IF/EVALUATE/WHEN, aninhamento, GO TO e chamadas a outros programas.
O inventário apoiou a escolha dos quatro programas do experimento: DBCRFUN,
XFRFUN, BNK1CRA e BNK1TFN.

```
python inventario_cbsa.py --origem ../../DATASET/ORIGINAL/cobol_src --saida inventario.csv
```

Usa só a biblioteca padrão do Python (3.8+). Não altera os arquivos de origem.
