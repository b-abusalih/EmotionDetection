# Emotion detection in social data

**[Heliyon · 2023](https://doi.org/10.1016/j.heliyon.2023.e15926)** · [Labelled texts](data/dataset_original.csv) · [Service scores](experiments/) · [Run the notebooks](#run-the-notebooks) · [Cite this work](#citation)

How consistently do eight emotion analysis services score the same texts? The Heliyon study compared the services on two corpora. This repository covers **Dataset 1**, with 20,000 labelled texts, archived scores and two Jupyter notebooks. You can analyse the scores offline without sending any text to a provider.

![Dataset 1 contains 6,761 joy, 5,797 sadness, 2,709 anger, 2,373 fear, 1,641 love and 719 surprise labels.](overview.svg)

## Find the analysis behind a figure

| Paper | Start here | What you can examine |
| --- | --- | --- |
| Figure 2 | [Reference corpus](data/dataset_original.csv) | Distribution of the six reference labels |
| Dataset 1 score distributions | [Visualisation notebook](experiments/DS1-Visulisation.ipynb) | How each service distributes its scores across the four shared emotions |
| Figure 6 | [Correlation notebook](experiments/correlation-analysis/Correlation1-Dataset1.ipynb) | Pairwise Pearson correlations between services for each emotion |

The separate bank conversation corpus used for Dataset 2 is outside this release. The saved scores reflect the services at the time of the study. Responses from current versions may differ.

## Inspect the reference labels

Run this example from the repository root with standard Python.

```python
from collections import Counter
import csv

with open("data/dataset_original.csv", encoding="utf-8-sig", newline="") as f:
    records = list(csv.DictReader(f))

assert len(records) == len({r["ID"] for r in records}) == 20_000
print(Counter(r["emotion"] for r in records).most_common())
print("Distinct texts", len({r["text"] for r in records}))
```

Each `ID` is unique. The 20,000 rows contain 19,948 distinct text strings, so joining on text alone can introduce duplicate matches.

## Run the notebooks

Use a fresh Python environment. The original notebooks identify Python 3.9.7 in their metadata. Their imports require pandas, NumPy, Matplotlib, seaborn, SciPy and scikit-learn.

```bash
python -m pip install jupyterlab pandas numpy matplotlib seaborn scipy scikit-learn
python prepare_notebooks.py
python -m jupyterlab ../emotion-dataset1-work
```

The [preparation script](prepare_notebooks.py) places the labelled corpus beside the first notebook, as its relative paths require. It copies both notebooks and their inputs to a new folder. It stops if the destination already exists.

1. Open `DS1-Visulisation.ipynb` in the working folder and run the cells in order. The two TextProbe cells write to the same JPEG filename. Save the first image separately if you need both versions.
2. Open `correlation-analysis/Correlation1-Dataset1.ipynb` in its own folder to calculate and plot four correlation matrices.

## Read the service outputs

Each file contains 20,000 rows. The four standard column headings are `Anger`, `Fear`, `Joy` and `Sadness`. Two files use spelling or case variants.

| Service | Archived scores | Headings |
| --- | --- | --- |
| CrystalFeel | [crystalfeel.csv](experiments/crystalfeel.csv) | Standard |
| IBM Watson NLU | [ibm_nlu.csv](experiments/ibm_nlu.csv) | Standard |
| NLP Cloud | [nlpcloud.csv](experiments/nlpcloud.csv) | Standard |
| ParallelDots | [paralleldots_emotions.csv](experiments/paralleldots_emotions.csv) | Standard |
| Senpy | [senpy.csv](experiments/senpy.csv) | Standard |
| Symanto Ekman | [symanto_ekman.csv](experiments/symanto_ekman.csv) | Lowercase `sadness` |
| Text2Emotion | [text2emotions.csv](experiments/text2emotions.csv) | `Angry` in place of `Anger` |
| TextProbe | [textprobe.csv](experiments/textprobe.csv) | Standard |

- **Alignment.** The score files have no ID column. Preserve row order and verify the mapping to reference records before joining. Equal row counts alone cannot establish alignment.
- **Coverage.** Love and surprise appear in the reference corpus but lack corresponding score columns. Document how your evaluation handles these classes.
- **Scale.** Retain the original values. For example, CrystalFeel scores range from −0.005 to 1.108. A probability interpretation would require further justification.

## Check agreement for one emotion

Each input below contains eight service columns. Some score vectors recur. To match the notebook calculation, retain repeated rows.

| Input | Rows | Distinct score vectors |
| --- | ---: | ---: |
| [Anger](experiments/correlation-analysis/anger.csv) | 5,004 | 2,709 |
| [Fear](experiments/correlation-analysis/fear.csv) | 6,198 | 2,373 |
| [Joy](experiments/correlation-analysis/joy.csv) | 15,431 | 6,760 |
| [Sadness](experiments/correlation-analysis/sad.csv) | 7,582 | 5,797 |

```python
import pandas as pd

scores = pd.read_csv("experiments/correlation-analysis/joy.csv")
assert scores.shape == (15_431, 8)
print(scores.corr(method="pearson").round(3))
```

The resulting 8 × 8 matrix measures linear association between services. Two services can correlate strongly while differing systematically in score magnitude or agreement with the reference label.

## Citation

Bilal Abu-Salih, Mohammad Alhabashneh, Dengya Zhu, Albara Awajan, Yazan Alshamaileh, Bashar Al-Shboul, Mohammad Alshraideh (2023). [Emotion detection of social data: APIs comparative study](https://doi.org/10.1016/j.heliyon.2023.e15926). *Heliyon*, **9**(5), e15926.

[BibTeX](paper.bib) · [Citation metadata](CITATION.cff) · [Open-access article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10172785/)

Record the commit used in your analysis. The figures and counts here refer to [`c472ea89`](https://github.com/b-abusalih/EmotionDetection/tree/c472ea89b4a9779f96abca9d3dc9afe21e2163ab). [SHA256SUMS](SHA256SUMS) lists the checksums of the original research files.
