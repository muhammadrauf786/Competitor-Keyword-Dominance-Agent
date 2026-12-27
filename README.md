# Competitor Keyword Dominance Agent: Keyword Gap to Pillar Outline

A small Python experiment that reads competitor keyword rows from JSON and asks an LLM to propose a content gap, a pillar page H1, and an H2 and H3 outline.

Full write-up: https://muhammadrauf.com/competitor-keyword-analysis-python/

## Scope, read first

This is a prompt sketch, not a competitor research pipeline. It does not fetch competitor data, compare your own rankings, score opportunities, cluster topics, inspect search results, or save a report. Without the OpenAI package it prints a fixed mock strategy about automating SEO tasks and exits zero, even for an empty list or an unrelated niche. Without an API key it prints a short mock and also exits zero. Check the output before using any recommendation.

## Features

- JSON loading for competitor keyword rows with volume and difficulty
- Niche aware prompt asking for a gap, pillar H1, and semantic outline
- Markdown strategy printed to the terminal
- Sample competitor data included

## Installation

```bash
git clone https://github.com/muhammadrauf786/Competitor-Keyword-Dominance-Agent.git
cd Competitor-Keyword-Dominance-Agent
pip install -r requirements.txt
python src/seo_agent.py --data competitors.json --niche "AI Productivity Tools"
```

Set OPENAI_API_KEY in your environment for a real model call. Python 3.9 or newer. Sample volumes are mock data, not market evidence.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists and passed on 2026-12-27. The command line was also run with the sample file, a missing file, malformed JSON, an empty list, a JSON object instead of a list, and an unrelated niche. Live model output was not verified in that check because the OpenAI package was unavailable.

## Limitations

- No own site baseline, so a competitor list is not a true keyword gap
- No scoring formula, clustering, intent check, SERP inspection, or cannibalisation check
- Input shape is not validated beyond JSON parsing; empty and wrong shaped data can still produce mock success
- Fixed mock strategy without the package, short mock without a key, both exit zero
- Model errors are returned as strategy text under the success banner
- Competitor text is pasted into the prompt, so prompt injection is not isolated
- Hardcoded older model, unpinned openai dependency, mixed old and new client setup, no timeout or retry
- Reply capped at 600 tokens and printed only, with no saved audit trail

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Schema validation, loud failure, deterministic scoring, and own ranking comparison are the highest value first fixes.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related SEO and AI automation work: https://muhammadrauf.com/ai-solutions/
