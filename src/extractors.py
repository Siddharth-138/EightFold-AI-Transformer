import csv
import json

def extract_csv(filepath: str) -> dict:
    """Extracts candidate data from a Recruiter CSV."""
    extracted = {"source": "recruiter_csv", "data": {}}
    try:
        with open(filepath, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Basic mapping from CSV headers
                extracted["data"] = {
                    "full_name": row.get("name", ""),
                    "emails": [row.get("email")] if row.get("email") else [],
                    "phones": [row.get("phone")] if row.get("phone") else [],
                    "experience": [{"company": row.get("current_company"), "title": row.get("title")}]
                }
                break # Assuming one candidate per run for simplicity
    except Exception:
        pass # Degrade gracefully on missing/garbage source
    return extracted

def extract_github(filepath: str) -> dict:
    """Extracts candidate data from a GitHub API JSON blob."""
    extracted = {"source": "github_api", "data": {}}
    try:
        with open(filepath, mode='r', encoding='utf-8') as f:
            data = json.load(f)
            extracted["data"] = {
                "full_name": data.get("name", ""),
                "links": [data.get("html_url")] if data.get("html_url") else [],
                # Dummy extraction mapping languages to skills
                "skills": [{"name": lang} for lang in data.get("languages", [])]
            }
    except Exception:
        pass
    return extracted