# war.gov UFO Document Scraper

Downloads all UFO disclosure documents from the [war.gov UFO disclosure portal](https://www.war.gov/UFO/) as PDF files.

## What it does

Iterates through every paginated record on the war.gov UFO document listing, opens each record's detail modal, follows the download link in a new tab, and saves the resulting PDF to a local `downloads/` folder. Progress is logged to stdout.

## Requirements

- Python 3.8+
- [Camoufox](https://github.com/daijro/camoufox) (anti-fingerprint browser automation)

## Setup

```bash
pip install -r requirements.txt
playwright install firefox
```

## Usage

```bash
python scrape.py
```

Downloaded PDFs are saved to `downloads/` in the current working directory.
