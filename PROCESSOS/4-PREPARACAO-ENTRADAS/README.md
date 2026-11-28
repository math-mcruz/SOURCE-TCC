# 4. Preparação das entradas

| Pasta | Conteúdo |
|---|---|
| `ETAPA 1/` | `limpa_comentarios.py`: tira os comentários do código e confere que código e comentários juntos reproduzem o arquivo original |
| `ETAPA 2/` | `monta_prompt.py`: junta prompt e código limpo num arquivo de entrada, pronto para colar no chat, e calcula o SHA-256 |
| `ETAPA 3/` | `complexidade_regras.csv`: complexidade de cada regra do gabarito V11 (linear ou não linear) |

```
python limpa_comentarios.py DBCRFUN XFRFUN      # sem argumentos, processa os quatro programas
python monta_prompt.py --prompt prompt_A_zeroshot.txt --codigo DBCRFUN_limpo.cbl
```

O `limpa_comentarios.py` precisa do `<PROGRAMA>.cbl` na mesma pasta e gera
`<PROGRAMA>_limpo.cbl`, `comentarios_<PROGRAMA>.txt` e `depuracao_<PROGRAMA>.txt`.

A complexidade final, com o gabarito V12, está em
`7-AVALIACAO-SEMANTICA/REGRAS/COMPLEXIDADE`.
