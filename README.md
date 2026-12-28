# Federated Evolution without Local Models

[Paper (PDF)](example_paper.pdf) · [LaTeX source](example_paper.tex) · [References](example_paper.bib) · [Figures](figures/)

Federated Evolution (FE) places non-parametric learning at clients with API access and parametric learning at the model server. FedEvo uses validated client skills to generate successful demonstrations on public tasks. The server trains a shared model that runs without a skill library.

## Build the paper

The manuscript uses the ICML 2027 anonymous submission template. Set `example_paper.tex` as the main file in Overleaf, or run the following commands from the repository root with a standard TeX Live installation.

```sh
pdflatex example_paper.tex
bibtex example_paper
pdflatex example_paper.tex
pdflatex example_paper.tex
```

## Redraw the figures

The five vector PDFs are included, so the paper builds without Python. To regenerate them with NumPy and Matplotlib installed, run

```sh
python figures/draw.py
```

The plotting script contains the aggregate values used in the figures. The experimental settings and per-seed results are in Appendices A and B. This repository contains the manuscript and figure sources.
