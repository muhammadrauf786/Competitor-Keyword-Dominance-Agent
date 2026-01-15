# Autonomous SEO Strategist (Competitor Keyword Dominance Agent)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This project acts as an automated SEO Content Manager. Given a JSON file representing the keywords your competitors are currently ranking for, the agent analyzes the gaps, formulates a counter-strategy, and generates a structured outline for a "Pillar Page" designed to outrank them.

## Features
- **Data Ingestion:** Reads competitor keyword data (mocked via JSON).
- **Strategic Analysis:** Identifies content gaps and high-value opportunities.
- **Outline Generation:** Produces a highly optimized HTML/Markdown structure (H1, H2s, H3s) for the new article.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the SEO Agent by pointing it to your competitor data:
```bash
python src/seo_agent.py --data competitors.json --niche "AI Productivity Tools"
```
