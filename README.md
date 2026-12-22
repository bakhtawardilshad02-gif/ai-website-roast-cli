# AI Website Roast CLI

**Internship Reference:** Cortexis Solution Hub (`CSH/INT-2026-0004`)  
**Author:** Bakhtawar Dilshad

A Python CLI tool that fetches live webpages, extracts structural and on-page SEO/accessibility metrics, scores page quality using heuristic rules, validates output against a strict Pydantic `RoastReport` schema, and exports structured `.json` and `.md` audit reports.

---

## Project Structure

```text
pydantic-roast-lab/
├── models.py          # Pydantic schemas (RoastRequest, RoastReport)
├── scraper.py         # Live HTTP fetching (httpx) & HTML parsing (BeautifulSoup4)
├── reporter.py        # Heuristic scoring, Pydantic validation & Markdown/JSON export
├── roast_cli.py       # Command-line entrypoint
├── samples/           # Generated sample audit artifacts
│   ├── example_com.json
│   ├── example_com.md
│   ├── python_org.json
│   └── python_org.md
└── README.md
## Setup & Run Guide

1. Download the repository (**Code → Download ZIP** and extract) and open the folder in Command Prompt.
2. Create and activate a virtual environment:
   ```cmd
   python -m venv .venv
   .venv\Scripts\activate
   ## Install dependencies
   pip install pydantic httpx beautifulsoup4
   python roast_cli.py --url [https://example.com](https://example.com) --tone brutal --out samples/example_com
