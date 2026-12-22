import json
from dataclasses import asdict
from models import RoastReport
from scraper import PageFacts


def build_heuristic_report(facts: PageFacts, tone: str = "sharp_but_constructive") -> dict:
    score = 100
    issues: list[str] = []
    wins: list[str] = []

    if facts.load_time_ms > 2500:
        score -= 15
        issues.append(f"Slow initial response ({facts.load_time_ms} ms).")
    else:
        wins.append(f"Responsive load time ({facts.load_time_ms} ms).")

    if not facts.meta_description:
        score -= 12
        issues.append("Missing meta description for search snippets.")
    else:
        wins.append("Meta description is present.")

    if len(facts.h1_tags) == 0:
        score -= 18
        issues.append("No H1 heading found; above-the-fold hierarchy is unclear.")
    elif len(facts.h1_tags) > 1:
        score -= 8
        issues.append(f"Multiple H1 tags ({len(facts.h1_tags)}) dilute headline focus.")

    if facts.images_without_alt > 0:
        penalty = min(15, facts.images_without_alt * 2)
        score -= penalty
        issues.append(f"{facts.images_without_alt} images are missing alt text.")

    if facts.word_count < 120:
        score -= 10
        issues.append(f"Thin copy ({facts.word_count} words); may lack proof or clarity.")

    score = max(0, min(100, score))
    if not issues:
        issues.append("No major structural defects detected; focus on conversion copy.")
    if not wins:
        wins.append("Page loaded cleanly with HTTP 200.")

    validated = RoastReport(
        url=facts.url,
        overall_score=score,
        top_issues=issues[:5],
        quick_wins=wins[:5],
    )

    payload = validated.model_dump()
    payload["tone"] = tone
    payload["facts"] = asdict(facts)
    return payload


def to_markdown(report: dict) -> str:
    facts = report["facts"]
    lines = [
        f"# Website Roast: {report['url']}",
        f"- **Score:** {report['overall_score']}/100",
        f"- **Tone:** {report['tone']}",
        f"- **Title:** {facts['title']}",
        f"- **Load Time:** {facts['load_time_ms']} ms | **Words:** {facts['word_count']}",
        "",
        "## Top Issues",
    ]
    lines.extend(f"- {item}" for item in report["top_issues"])
    lines.extend(["", "## Quick Wins"])
    lines.extend(f"- {item}" for item in report["quick_wins"])
    return "\n".join(lines)


def save_sample_report(report: dict, out_prefix: str) -> None:
    with open(f"{out_prefix}.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    with open(f"{out_prefix}.md", "w", encoding="utf-8") as f:
        f.write(to_markdown(report))
        
       