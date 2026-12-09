# 9. Análise comparativa

Comparação dos resultados entre modelos e prompts, com o critério definido na
Seção 3.6 (a diferença é relevante quando as faixas de mínimo a máximo das três
rodadas não se sobrepõem), e com os trabalhos relacionados. A discussão está no
Capítulo 4 da monografia, e a comparação com os trabalhos relacionados, na
Seção 5.3.

| Arquivo | Conteúdo |
|---|---|
| `ANALISE/ANALISE-COMPARATIVA.md` | Tabelas, aplicação do critério e decisões da análise |
| `GRAFICOS/fig_metricas_modelo_prompt.pdf` | Precisão, revocação e F1 por modelo e prompt (média e faixa das três rodadas) |
| `GRAFICOS/fig_complexidade.pdf` | Taxa de alucinação e revocação por complexidade da regra |
| `GRAFICOS/SCRIPT-GRAFICOS/graficos_resultados.py` | Gera as figuras do Capítulo 4 |
| `GRAFICOS/SCRIPT-GRAFICOS/EXECUCOES-RESUMO.csv` | Cópia do CSV do passo 8, entrada do script |

## Geração dos gráficos

O script usa Python, matplotlib e uma instalação LaTeX com `lmodern` e `cm-super`.

A partir da raiz do repositório:

```bash
python -m pip install matplotlib
cd "PROCESSOS/9-ANALISE-COMPARATIVA/GRAFICOS/SCRIPT-GRAFICOS"
python graficos_resultados.py EXECUCOES-RESUMO.csv saida
```

O comando gera `fig_metricas_modelo_prompt.pdf` e `fig_complexidade.pdf` na
pasta `saida/`, sem sobrescrever as figuras guardadas em `GRAFICOS/`. As mesmas
figuras também estão em
[DATASET/EXPERIMENTO/COMPLETO/ETAPA 5](../../DATASET/EXPERIMENTO/COMPLETO/ETAPA%205/ANALISE-COMPARATIVA/GRAFICOS/).
