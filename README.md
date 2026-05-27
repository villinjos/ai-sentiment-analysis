# Stakeholder Sentiment Analysis — AI/NLP Project

A Python tool that analyses stakeholder feedback using NLP-based sentiment classification, theme extraction, and automated reporting. Built to demonstrate applied AI skills in a real-world project management context.

---

## What it does

- Classifies each piece of stakeholder feedback as **Positive**, **Neutral**, or **Negative**
- Assigns a confidence score (0.0 – 1.0)
- Extracts key project themes (delivery, tooling, communication, visibility, etc.)
- Generates a summary report with satisfaction rate, theme frequency, and at-risk stakeholders
- Exports results to a structured JSON file

---

## Why this project

In my work as a Business Analyst and Technical Project Manager, I conducted AI-powered stakeholder sentiment analysis to improve project alignment — contributing to a 15% increase in stakeholder satisfaction across programmes. This project is a reproducible, code-based version of that workflow, built to demonstrate empirical research thinking: define the problem, design a method, measure outcomes, iterate.

It also reflects my interest in how AI systems can be evaluated and audited — a question that extends naturally into AI safety research around scalable oversight and measurable alignment metrics.

---

## Project structure

```
ai-sentiment-analysis/
│
├── sentiment_analysis.py   # Main analysis script
├── results.json            # Auto-generated output after running
└── README.md               # This file
```

---

## How to run

**Requirements:** Python 3.8+. No external libraries needed — uses only the Python standard library.

```bash
# Clone the repo
git clone https://github.com/josephorribhabor/ai-sentiment-analysis.git
cd ai-sentiment-analysis

# Run the analysis
python sentiment_analysis.py
```

**Expected output:**

```
Running stakeholder sentiment analysis...

════════════════════════════════════════════════════════════
  STAKEHOLDER SENTIMENT ANALYSIS REPORT
════════════════════════════════════════════════════════════

  INDIVIDUAL RESULTS
────────────────────────────────────────────────────────────
  ✅  [Positive ]  Product Team
       Score: 0.83  |  Themes: workflow
  ...

  SUMMARY
────────────────────────────────────────────────────────────
  Total responses    : 10
  Average score      : 0.63 / 1.0
  Satisfaction rate  : 70%
  Positive           : 7
  Neutral            : 1
  Negative           : 2

  TOP THEMES:
    delivery           ███ (3)
    visibility         ███ (3)
    ...
```

---

## How to extend it

This project is intentionally simple so the logic is auditable. Possible extensions:

- Swap the keyword classifier for a transformer model (e.g. `distilbert-base-uncased-finetuned-sst-2-english` via HuggingFace)
- Add a CSV input reader to load real feedback data
- Build a Power BI / matplotlib visualisation layer on top of `results.json`
- Fine-tune on domain-specific project management feedback

---

## Author

**Joseph Orribhabor**
Business Analyst & Technical Project Manager transitioning into AI Safety Research
[LinkedIn](https://linkedin.com/in/joseph-orribhabor) | [Portfolio](https://josephorribhabor.my.canva.site/master-portfolio-site)
