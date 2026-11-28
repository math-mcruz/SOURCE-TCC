# 4. Preparação das entradas

| Pasta | Conteúdo |
|---|---|
| `ETAPA 1/` | `limpa_comentarios.py`: tira os comentários do código e confere que código e comentários juntos reproduzem o arquivo original |
| `ETAPA 2/` | `monta_prompt.py`: junta prompt e código limpo num arquivo de entrada, pronto para colar no chat, e calcula o SHA-256 |
| `ETAPA 3/` | `complexidade_regras.csv`: complexidade de cada regra do gabarito V11 (linear ou não linear) |

## Execução

Os scripts leem e gravam na pasta em que são executados. Para não alterar os
arquivos do experimento, use uma pasta de teste. A partir da raiz do repositório:

```bash
mkdir -p teste
cp DATASET/EXPERIMENTO/COMPLETO/AMOSTRAGEM/*.cbl teste/
cd teste
python "../PROCESSOS/4-PREPARACAO-ENTRADAS/ETAPA 1/limpa_comentarios.py"
python "../PROCESSOS/4-PREPARACAO-ENTRADAS/ETAPA 2/SCRIPT/monta_prompt.py" --prompt ../PROCESSOS/3-PROMPTS/prompt_A_zeroshot.txt --codigo DBCRFUN_limpo.cbl
```

Sem argumentos, o `limpa_comentarios.py` processa os quatro programas e gera
`<PROGRAMA>_limpo.cbl`, `comentarios_<PROGRAMA>.txt` e `depuracao_<PROGRAMA>.txt`.
O `monta_prompt.py` gera `entrada_A_zeroshot_DBCRFUN.txt` e mostra o SHA-256, que
deve ser igual ao registrado na planilha de execuções. Repita com os demais
programas e prompts, se necessário. Apague a pasta `teste/` ao terminar.

A complexidade final, com o gabarito V12, está em
[7-AVALIACAO-SEMANTICA/REGRAS/COMPLEXIDADE](../7-AVALIACAO-SEMANTICA/REGRAS/COMPLEXIDADE/).
