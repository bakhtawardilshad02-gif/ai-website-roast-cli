## Setup & Run Guide

1. Download the repository (**Code → Download ZIP**), extract it, and open the folder in Command Prompt.
2. Create and activate a virtual environment, install dependencies, and run a sample:

```cmd
python -m venv .venv
.venv\Scripts\activate
pip install pydantic httpx beautifulsoup4
python roast_cli.py --url [https://example.com](https://example.com) --tone brutal --out samples/example_com
