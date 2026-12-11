# Fisica per le superiori

Sito statico con teoria ed esercizi svolti, pubblicato con GitHub Pages.

- `index.html`: home del corso; `gravitazione/`, `onde/` ed `elettrostatica/`: lezioni, verifica e formulario di ogni unità.
- `assets/style.css`: stile comune, con i colori dei riquadri del corso di Fisica per Medicina.
- `figure/src/figure.tex`: figure e grafici in TikZ/pgfplots, convertiti in SVG in `assets/fig/`.
- `tools/numeri.py`, `tools/numeri_onde.py` e `tools/numeri_elettrostatica.py`: calcolano tutti i risultati degli esercizi.
- `tools/linee_di_campo.py`: genera le linee di campo delle figure con due cariche (`figure/src/linee_*.tex`).

## Figure

```
cd figure && pdflatex -output-directory build src/figure.tex
for i in $(seq 1 43); do pdftocairo -svg -f $i -l $i build/figure.pdf ../assets/fig/f$(printf %02d $i).svg; done
```

## Controlli prima del deploy

```
python3 tools/controlla.py                                   # link, ancore, tag, formule, testo da docente (1 s)
uv run --with playwright python tools/controlla_layout.py    # niente scroll orizzontale a 360 e 768 px
```

Gli stessi controlli girano in GitHub Actions a ogni push su `main`: il sito si pubblica solo se passano.
