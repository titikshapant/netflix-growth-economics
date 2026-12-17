# Netflix: How It Makes Money From Content, Subscribers and Regions (2018-2023)

Titiksha Pant | IIT Jodhpur

*Originally developed as coursework for Visualization and Storytelling with Data at IIT Jodhpur, then extended into this portfolio case study.*

> **Note:** This is a learning project built on public Netflix filings. Figures were transcribed by hand and may contain errors, so please verify them against the original reports before relying on them. Not investment advice. Not affiliated with or endorsed by Netflix.

## Questions
1. Did revenue grow faster than content cost, and how much margin did that unlock?
2. What happened to subscriber growth after paid sharing launched?
3. Which regions earn less revenue than their share of members?

## Headline findings
- Content efficiency rose from 2.10x to 2.38x, and operating margin from 10.2% to 20.6%. Falling content cost explains about 53% of the margin gain.
- Paid net additions were 29.5M in 2023 vs 8.9M in 2022, after paid sharing launched.
- APAC has 17% of members but 11% of revenue. Revenue per member is $7.31, against $16.64 in the US and Canada.

## What I would recommend
- Grow revenue per member through pricing and plan mix, not more content volume.
- Track retention separately for new "formerly shared" accounts and long-time members.
- In APAC, test a low-cost mobile or ad-supported plan with an upgrade path.

## Data notes
- Netflix does not publish churn. The churn chart is a labelled scenario with assumed inputs, not real data.
- Content cost = amortization of content assets (accounting cost, not cash spent).
- Paid sharing launched alongside other changes, so the growth jump shows association, not proof of cause.
- Sources: see `data/DATA_SOURCES.md`.

## Project structure
```
data/        CSV files and sources
src/         metrics.py (calculations), charts.py (Plotly charts), build_charts.py
notebooks/   analysis.ipynb (the full analysis)
charts/      interactive HTML charts (open in a browser)
```

## Run it
```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
python -m src.build_charts    # creates the HTML charts in charts/
```
Then open `notebooks/analysis.ipynb` in VS Code.

Built with Python, pandas and Plotly.

**Live report:** https://titikshapant.github.io/netflix-growth-economics/
