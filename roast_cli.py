import argparse
from pathlib import Path
from reporter import build_heuristic_report, save_sample_report
from scraper import collect_page_facts


def main() -> None:
    parser = argparse.ArgumentParser(description="AI Website Roast CLI")
    parser.add_argument("--url", required=True, help="Target website URL")
    parser.add_argument("--tone", default="sharp_but_constructive")
    parser.add_argument("--out", default="samples/report", help="Output path prefix without extension")
    args = parser.parse_args()

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    facts = collect_page_facts(args.url)
    report = build_heuristic_report(facts, tone=args.tone)
    save_sample_report(report, str(out_path))
    print(f"Saved {out_path}.md and {out_path}.json (score: {report['overall_score']}/100)")


if __name__ == "__main__":
    main()