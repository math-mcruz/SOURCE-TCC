"""Gráficos dos Resultados (TCC): gera dois PDFs vetoriais a partir de EXECUCOES-RESUMO.csv.

Uso: python3 graficos_resultados.py EXECUCOES-RESUMO.csv pasta_de_saida

1. fig_metricas_modelo_prompt.pdf: precisão, revocação e F1 por modelo e prompt
   (média das três rodadas, com barra de mínimo a máximo) - bloco 1 do Resumo.
2. fig_complexidade.pdf: taxa de alucinação e revocação por nível de complexidade
   (todas as rodadas e prompts somados) - bloco 4 do Resumo.

Convenções das figuras da monografia: Claude Sonnet 5.5 em azul #1F497D, GPT-6 Sol em
laranja #B35900; sem título na imagem; rótulos em português com vírgula decimal;
fonte Latin Modern (via LaTeX); distinção também por forma do marcador e hachura,
para impressão em preto e branco.
"""
import csv, os, sys
import matplotlib
matplotlib.use('pdf')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator

CSV, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

AZUL, LARANJA = '#1F497D', '#B35900'
MODELOS = [('Claude Sonnet', 'Claude Sonnet 5.5', AZUL, 'o', ''),
           ('GPT-6 Sol', 'GPT-6 Sol', LARANJA, 's', '////')]
CM = 1 / 2.54
plt.rcParams.update({
    'text.usetex': True,
    'text.latex.preamble': r'\usepackage[T1]{fontenc}\usepackage{lmodern}',
    'font.family': 'serif', 'font.size': 9, 'axes.labelsize': 9,
    'xtick.labelsize': 8.5, 'ytick.labelsize': 8.5, 'legend.fontsize': 9,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.edgecolor': '#555555', 'axes.linewidth': 0.6,
    'xtick.color': '#333333', 'ytick.color': '#333333',
    'xtick.major.width': 0.6, 'ytick.major.width': 0.6,
    'pdf.fonttype': 42,
})

def num(s):  # "98,0%" -> 0.980
    return float(s.replace('%', '').replace(',', '.')) / 100

def virgula(casas, pct=False):
    def f(v, _):
        t = f'{v:.{casas}f}'.replace('.', '{,}')
        return t + (r'\%' if pct else '')
    return FuncFormatter(f)

rows = list(csv.reader(open(CSV, encoding='utf-8')))
def bloco(titulo):
    i = next(k for k, r in enumerate(rows) if r[0].startswith(titulo))
    out = []
    for r in rows[i + 1:]:
        if not any(c.strip() for c in r):
            break
        out.append(r)
    return out

# ---------- Figura 1: bloco 1 ----------
b1 = {(r[0], r[1]): r for r in bloco('1. Resultado final')[2:]}
METRICAS = [('Precisão', 3, (0.86, 1.00), 0.02, True),
            ('Revocação', 6, (0.70, 0.90), 0.05, True),
            ('F1', 9, (0.82, 0.96), 0.02, False)]
PROMPTS = ['A', 'B', 'C']
fig, axes = plt.subplots(1, 3, figsize=(16 * CM, 6.2 * CM))
for ax, (nome, j, lim, passo, pct) in zip(axes, METRICAS):
    for k, (chave, rotulo, cor, marc, _) in enumerate(MODELOS):
        dx = -0.13 if k == 0 else 0.13
        for p_i, p in enumerate(PROMPTS):
            r = b1[(chave, p)]
            media, mn, mx = (num(r[j]), num(r[j + 1]), num(r[j + 2]))
            fator = 100 if pct else 1
            ax.errorbar(p_i + dx, media * fator,
                        yerr=[[(media - mn) * fator], [(mx - media) * fator]],
                        fmt=marc, color=cor, markersize=5.5, markeredgecolor='white',
                        markeredgewidth=0.8, elinewidth=1.2, capsize=3, capthick=1.2,
                        label=rotulo if p_i == 0 else None, zorder=3)
    fator = 100 if pct else 1
    ax.set_ylim(lim[0] * fator, lim[1] * fator)
    ax.yaxis.set_major_locator(MultipleLocator(passo * fator))
    ax.yaxis.set_major_formatter(virgula(0 if pct else 2, pct))
    ax.set_xticks(range(3), [rf'\textbf{{{p}}}' for p in PROMPTS])
    ax.set_xlim(-0.55, 2.55)
    ax.set_xlabel('Prompt')
    ax.set_ylabel(nome)
    ax.grid(axis='y', color='#DDDDDD', linewidth=0.5, zorder=0)
    ax.tick_params(axis='x', length=0)
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc='upper center', ncol=2, frameon=False, bbox_to_anchor=(0.5, 1.0),
           handletextpad=0.4, columnspacing=2.0)
fig.tight_layout(rect=(0, 0, 1, 0.92), w_pad=1.6)
fig.savefig(os.path.join(OUT, 'fig_metricas_modelo_prompt.pdf'))
plt.close(fig)

# ---------- Figura 2: bloco 4 ----------
b4 = {(r[0], r[1]): r for r in bloco('4. Por complexidade')[1:]}
NIVEIS = [('Linear', 'Linear\n(13 regras)'), ('Não linear', 'Não linear\n(22 regras)')]
PAINEIS = [('Taxa de alucinação', 4, (0, 10), 2), ('Revocação', 7, (0, 100), 20)]
fig, axes = plt.subplots(1, 2, figsize=(16 * CM, 6.2 * CM))
larg = 0.34
for ax, (nome, j, lim, passo) in zip(axes, PAINEIS):
    for k, (chave, rotulo, cor, _, hach) in enumerate(MODELOS):
        dx = -larg / 2 - 0.01 if k == 0 else larg / 2 + 0.01
        for n_i, (nivel, _) in enumerate(NIVEIS):
            v = num(b4[(chave, nivel)][j]) * 100
            ax.bar(n_i + dx, v, width=larg, color=cor if not hach else 'white',
                   edgecolor=cor, hatch=hach, linewidth=1.0,
                   label=rotulo if n_i == 0 else None, zorder=3)
            ax.text(n_i + dx, v + (lim[1] - lim[0]) * 0.02,
                    f'{v:.1f}'.replace('.', '{,}') + r'\%', ha='center', va='bottom',
                    fontsize=8.5, color='#222222', zorder=4)
    ax.set_ylim(*lim)
    ax.yaxis.set_major_locator(MultipleLocator(passo))
    ax.yaxis.set_major_formatter(virgula(0, True))
    ax.set_xticks(range(2), [r for _, r in NIVEIS])
    ax.set_xlim(-0.6, 1.6)
    ax.set_ylabel(nome)
    ax.grid(axis='y', color='#DDDDDD', linewidth=0.5, zorder=0)
    ax.tick_params(axis='x', length=0)
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc='upper center', ncol=2, frameon=False, bbox_to_anchor=(0.5, 1.0),
           handletextpad=0.5, columnspacing=2.0)
fig.tight_layout(rect=(0, 0, 1, 0.92), w_pad=3.0)
fig.savefig(os.path.join(OUT, 'fig_complexidade.pdf'))
plt.close(fig)
print('ok')
