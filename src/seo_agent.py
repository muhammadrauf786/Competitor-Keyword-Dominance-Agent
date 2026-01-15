import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def load_competitors(filepath: str) -> list:
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading competitor JSON: {e}")
        sys.exit(1)

def generate_seo_strategy(data: list, niche: str) -> str:
    if not openai:
        return f"# Mock SEO Strategy for '{niche}'\n\n## Gap Identified\n'Automate SEO tasks' is low difficulty.\n\n## Proposed Article\n**Title:** How to Automate SEO Tasks in 2026\n[Requires openai]"
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return f"# Mock SEO Strategy for '{niche}'\n\n[Requires OPENAI_API_KEY]"

    openai.api_key = api_key
    
    data_str = json.dumps(data, indent=2)
    
    sys_prompt = """You are an elite SEO Strategist and Content Manager.
I will give you a list of keywords competitors are ranking for, including search volume and difficulty.
Your goal is to formulate a 'Keyword Dominance Strategy'.
Output a Markdown document including:
1. Analysis of the best gap/opportunity.
2. A killer H1 Title for a pillar page.
3. A semantic outline (H2s and H3s) designed to completely outrank the competition."""
    
    user_prompt = f"Niche: {niche}\n\nCompetitor Data:\n{data_str}"
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=600
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {e}"

def main():
    parser = argparse.ArgumentParser(description="Autonomous SEO Strategist")
    parser.add_argument("--data", type=str, required=True, help="Path to JSON file with competitor keywords")
    parser.add_argument("--niche", type=str, required=True, help="The target industry or niche")
    args = parser.parse_args()

    print(f"[*] Loading competitor data from '{args.data}'...")
    competitors = load_competitors(args.data)
    
    print(f"[*] Target Niche: '{args.niche}'")
    print("[*] Formulating SEO Strategy...\n")
    
    strategy = generate_seo_strategy(competitors, args.niche)
    
    print("==================================================")
    print("           KEYWORD DOMINANCE STRATEGY")
    print("==================================================")
    print(strategy)

if __name__ == "__main__":
    main()
