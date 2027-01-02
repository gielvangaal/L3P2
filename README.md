# L3P2 — Mushroom ML

Schoolproject Data Engineering (leeruitkomst 2): binaire classificatie van paddenstoelen op basis van de **Primary Mushroom Dataset**. Het onderzoek is uitgevoerd volgens CRISP-DM, in twee iteraties met ieder twee modelleerrondes.

Dit is een **educatieve demonstratie**. Het model is onvoldoende betrouwbaar om de eetbaarheid van echte paddenstoelen te bepalen.

## Installatie

Clone de repository, open de projectmap in PyCharm (of een terminal) en installeer de dependencies in een virtual environment. Python 3.11 of hoger is vereist.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Selecteer in PyCharm de interpreter uit `.venv`.

## Volledig project uitvoeren

Start vanuit de projectmap:

```bash
python main.py
```

Het script:
1. Downloadt de oorspronkelijke dataset wanneer deze nog niet lokaal aanwezig is.
2. Voert alle acht notebooks in onderstaande volgorde uit.
3. Bewaart de uitgevoerde notebooks, inclusief tabellen en grafieken, in `notebooks/executed/`. De oorspronkelijke notebooks worden niet gewijzigd.
4. Start de Streamlit-applicatie met het definitieve Random Forest-model.

De totale uitvoering kan enkele minuten duren door de synthetische datageneratie en hyperparameteroptimalisatie. Bij een fout in een notebook stopt de uitvoering. Een bestaande synthetische dataset wordt hergebruikt; de lokale trainingsresultaten en modellen worden bij een volledige uitvoering opnieuw opgebouwd.

## Notebooks en iteraties

| Notebook | Onderdeel |
| --- | --- |
| `02_I-01_data_understanding.ipynb` | EDA, eerste analyse en initiële verwerking |
| `03_I-01_data_preparation.ipynb` | ETL, train/validation/test-split en synthetische data |
| `04_I-01_v1-modeling.ipynb` | Eerste modelleerronde, nulmeting |
| `04_I-01_v2-modeling.ipynb` | Hyperparameteroptimalisatie op recall |
| `03_I-02_data_preparation.ipynb` | Featurereductie naar acht features plus target |
| `04_I-02_v1-modeling.ipynb` | Modelleren met de gereduceerde dataset |
| `04_I-02_v2-modeling.ipynb` | Verdere hyperparameteroptimalisatie op F1-score |
| `05_evaluation.ipynb` | Eindevaluatie van het gekozen model op de testset |

In beide iteraties worden Decision Tree en Random Forest getraind en vergeleken op de oorspronkelijke en synthetisch aangevulde trainingsset. De synthetische data wordt eenmaal gegenereerd en in iteratie 2 hergebruikt met dezelfde featurereductie.

Het definitief gekozen model is `RF-original_I-02_v1`. De keuze is gebaseerd op de validatieresultaten; de onafhankelijke testset wordt gebruikt voor de eindevaluatie.

## Streamlit-applicatie

De toepassing bestaat uit één Python-bestand (`app.py`). Via de interface worden vijf soorten kenmerken ingevoerd, die worden omgezet naar de acht features van het opgeslagen Random Forest-model. De voorspelde klasse en klassekansen worden getoond. Er wordt geen aparte API of scikit-learn Pipeline gebruikt.

De applicatie wordt automatisch gestart door `main.py`. Als het model al lokaal aanwezig is, kan de interface ook afzonderlijk worden gestart:

```bash
streamlit run app.py --server.fileWatcherType none
```

Open [http://localhost:8501](http://localhost:8501) in de browser. Poort 8501 is de standaard van Streamlit, geen willekeurige poort. Gebruik bij een afwijkende poort de Local URL die in de terminal wordt getoond. Met de file watcher uitgeschakeld voorkom je de inotify-meldingen bij veel bestandswijzigingen. Herstart de applicatie na wijzigingen in de code.

Het vereiste modelbestand is `models/RF-original_I-02_v1.pkl`. Dit wordt lokaal gegenereerd door het bijbehorende modeling-notebook en staat niet in Git.

Stop de applicatie met Ctrl+C.

## Projectstructuur

```text
data/raw/                 # oorspronkelijke brondata
data/processed/           # verwerkte en synthetische datasets
models/                   # lokaal opgeslagen modellen
notebooks/                # analyse, ETL, modeling en evaluatie
notebooks/executed/       # uitgevoerde notebooks met resultaten (lokaal)
src/preprocessing.py      # decoderen, datatypes en encoding
src/synthetic.py          # synthetische datageneratie
src/modeling.py           # modeltraining en opslag
src/evaluation.py         # metrieken en visualisaties
docs/figures/             # ontwerpdiagrammen
main.py                   # volledige uitvoering en start Streamlit
app.py                    # gebruikersinterface en inputverwerking
requirements.txt          # dependencies
```

De brondata, verwerkte data, modellen en uitvoeringskopieën van notebooks worden niet gecommit.

## Brondata

Bij de eerste uitvoering downloadt `main.py` de originele `primary_data_edited.csv` uit een vaste versie van [ghattab/secondarydata](https://github.com/ghattab/secondarydata/tree/85201d1c7755929f8a183ea514f3809abbcf0fb1/data), met controle op de SHA-256-hash. Als downloaden niet mogelijk is, plaats het originele bestand handmatig in `data/raw/`.

Bron: Wagner, D., Heider, D., & Hattab, G. (2021). *Mushroom data creation, curation, and simulation to support classification tasks*. Scientific Reports. https://doi.org/10.1038/s41598-021-87602-3. Dataset: CC BY 4.0.
