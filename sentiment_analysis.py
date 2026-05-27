"""
Stakeholder Sentiment Analysis Tool
------------------------------------
Analyses stakeholder feedback using AI-powered NLP techniques.
Classifies sentiment, extracts key themes, and generates
a summary report — inspired by real-world project alignment work.

Author: Joseph Orribhabor
"""

import json
import statistics
from collections import Counter


# ── Sample stakeholder feedback dataset ─────────────────────────────────────
SAMPLE_FEEDBACK = [
    {"id": 1, "stakeholder": "Product Team",    "text": "The new workflow automation has significantly reduced our manual effort. Very satisfied with the outcome."},
    {"id": 2, "stakeholder": "Engineering",     "text": "Sprint planning is more structured now, but documentation could be clearer in some areas."},
    {"id": 3, "stakeholder": "Executive Sponsor","text": "Excellent progress on delivery timelines. The dashboard visibility has been a game changer for decisions."},
    {"id": 4, "stakeholder": "QA Team",         "text": "Testing cycles are still too long. We need better integration between dev and test environments."},
    {"id": 5, "stakeholder": "Client A",        "text": "Overall happy with the improvements. A few minor gaps remain but the team is responsive."},
    {"id": 6, "stakeholder": "Client B",        "text": "Response times have dropped dramatically. We feel heard and supported throughout the process."},
    {"id": 7, "stakeholder": "Operations",      "text": "Some processes are still unclear. Training on the new tools would be very helpful."},
    {"id": 8, "stakeholder": "Data Team",       "text": "The Power BI reports are excellent. Real-time visibility has improved our weekly stand-ups."},
    {"id": 9, "stakeholder": "Client C",        "text": "Disappointed with the rollout pace. Expected faster delivery of the promised features."},
    {"id": 10,"stakeholder": "HR",              "text": "Team morale has improved noticeably. The Agile ceremonies feel purposeful now."},
]

# ── Keyword-based sentiment classifier ──────────────────────────────────────
POSITIVE_WORDS = {
    "excellent", "satisfied", "great", "improved", "happy", "game changer",
    "responsive", "purposeful", "dramatically", "significantly", "outstanding",
    "helpful", "positive", "effective", "efficient", "strong", "better"
}

NEGATIVE_WORDS = {
    "unclear", "disappointed", "slow", "gaps", "long", "poor", "issue",
    "delayed", "missing", "problem", "difficult", "confused", "lacking"
}

NEUTRAL_WORDS = {
    "some", "few", "could", "need", "would", "still", "areas"
}


def classify_sentiment(text: str) -> dict:
    """Classify sentiment of a text as Positive, Negative, or Neutral."""
    words = text.lower().split()
    pos = sum(1 for w in words if any(pw in w for pw in POSITIVE_WORDS))
    neg = sum(1 for w in words if any(nw in w for nw in NEGATIVE_WORDS))

    if pos > neg:
        label = "Positive"
        score = round(0.5 + (pos / (pos + neg + 1)) * 0.5, 2)
    elif neg > pos:
        label = "Negative"
        score = round(0.5 - (neg / (pos + neg + 1)) * 0.5, 2)
    else:
        label = "Neutral"
        score = 0.5

    return {"label": label, "score": score, "positive_signals": pos, "negative_signals": neg}


def extract_themes(text: str) -> list:
    """Extract key project themes mentioned in feedback."""
    theme_map = {
        "workflow":       ["workflow", "process", "automation"],
        "documentation":  ["documentation", "docs", "unclear", "clarity"],
        "delivery":       ["delivery", "timeline", "pace", "rollout", "sprint"],
        "visibility":     ["dashboard", "report", "visibility", "data"],
        "communication":  ["responsive", "heard", "support", "training"],
        "tooling":        ["power bi", "tools", "integration", "environment"],
        "team":           ["morale", "team", "agile", "ceremonies", "stand-up"],
    }
    text_lower = text.lower()
    found = [theme for theme, keywords in theme_map.items()
             if any(kw in text_lower for kw in keywords)]
    return found if found else ["general"]


def analyse_all(feedback_list: list) -> list:
    """Run sentiment analysis and theme extraction on all feedback."""
    results = []
    for item in feedback_list:
        sentiment = classify_sentiment(item["text"])
        themes = extract_themes(item["text"])
        results.append({
            "id":          item["id"],
            "stakeholder": item["stakeholder"],
            "text":        item["text"],
            "sentiment":   sentiment["label"],
            "score":       sentiment["score"],
            "themes":      themes,
        })
    return results


def generate_report(results: list) -> dict:
    """Aggregate results into a summary report."""
    sentiments   = [r["sentiment"] for r in results]
    scores       = [r["score"] for r in results]
    all_themes   = [t for r in results for t in r["themes"]]

    sentiment_counts = Counter(sentiments)
    theme_counts     = Counter(all_themes)
    avg_score        = round(statistics.mean(scores), 2)
    total            = len(results)

    return {
        "total_responses":    total,
        "average_score":      avg_score,
        "sentiment_breakdown": {
            "Positive": sentiment_counts.get("Positive", 0),
            "Neutral":  sentiment_counts.get("Neutral", 0),
            "Negative": sentiment_counts.get("Negative", 0),
        },
        "satisfaction_rate":  f"{round(sentiment_counts.get('Positive', 0) / total * 100)}%",
        "top_themes":         theme_counts.most_common(5),
        "at_risk_stakeholders": [
            r["stakeholder"] for r in results if r["sentiment"] == "Negative"
        ],
    }


def print_report(results: list, report: dict):
    """Print a formatted analysis report to the console."""
    separator = "─" * 60

    print(f"\n{'═' * 60}")
    print("  STAKEHOLDER SENTIMENT ANALYSIS REPORT")
    print(f"{'═' * 60}\n")

    print("  INDIVIDUAL RESULTS")
    print(separator)
    for r in results:
        icon = "✅" if r["sentiment"] == "Positive" else ("⚠️ " if r["sentiment"] == "Negative" else "➖")
        print(f"  {icon}  [{r['sentiment']:8}]  {r['stakeholder']}")
        print(f"       Score: {r['score']}  |  Themes: {', '.join(r['themes'])}")
        print()

    print(separator)
    print("  SUMMARY")
    print(separator)
    print(f"  Total responses    : {report['total_responses']}")
    print(f"  Average score      : {report['average_score']} / 1.0")
    print(f"  Satisfaction rate  : {report['satisfaction_rate']}")
    print(f"  Positive           : {report['sentiment_breakdown']['Positive']}")
    print(f"  Neutral            : {report['sentiment_breakdown']['Neutral']}")
    print(f"  Negative           : {report['sentiment_breakdown']['Negative']}")
    print()
    print("  TOP THEMES:")
    for theme, count in report["top_themes"]:
        bar = "█" * count
        print(f"    {theme:<18} {bar} ({count})")
    print()
    if report["at_risk_stakeholders"]:
        print("  ⚠️  AT-RISK STAKEHOLDERS (negative sentiment):")
        for s in report["at_risk_stakeholders"]:
            print(f"    • {s}")
    print(f"\n{'═' * 60}\n")


def save_results(results: list, report: dict, path: str = "results.json"):
    """Save full analysis output to a JSON file."""
    output = {"summary": report, "detailed_results": results}
    with open(path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"  Results saved to {path}")


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("  Running stakeholder sentiment analysis...")
    results = analyse_all(SAMPLE_FEEDBACK)
    report  = generate_report(results)
    print_report(results, report)
    save_results(results, report)
