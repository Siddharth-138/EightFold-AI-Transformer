import json
import argparse
import csv
from src.extractors import extract_csv, extract_github
from src.merger import merge_profiles
from src.projector import apply_projection

def run_pipeline(csv_in: str, github_path: str, config_path: str, output_json: str = None, output_csv: str = None):
    # 1. Ingest & Extract
    csv_data = extract_csv(csv_in)
    gh_data = extract_github(github_path)
    
    # 2. Merge & Resolve
    canonical = merge_profiles(
        candidate_id="cand_001", 
        extractions=[csv_data, gh_data]
    )
    
    # 3. Load Runtime Config
    with open(config_path, 'r') as f:
        config = json.load(f)
        
    # 4. Project & Reshape
    final_output = apply_projection(canonical.model_dump(), config)
    
    # 5. Output JSON
    if output_json:
        with open(output_json, 'w', encoding='utf-8') as f:
            json.dump(final_output, f, indent=2)
        print(f"✅ JSON successfully written to {output_json}")
    else:
        print(json.dumps(final_output, indent=2))

    # 6. Output CSV
    if output_csv:
        # CSV requires flat data; we convert nested lists/dicts to strings
        flat_output = {k: str(v) if isinstance(v, (list, dict)) else v for k, v in final_output.items()}
        with open(output_csv, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=flat_output.keys())
            writer.writeheader()
            writer.writerow(flat_output)
        print(f"✅ CSV successfully written to {output_csv}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Multi-Source Candidate Transformer")
    parser.add_argument("--csv", required=True, dest="csv_in", help="Path to recruiter CSV input")
    parser.add_argument("--github", required=True, help="Path to GitHub JSON API response")
    parser.add_argument("--config", required=True, help="Path to output configuration JSON")
    parser.add_argument("--output", required=False, dest="output_json", help="Path to save the output JSON file")
    parser.add_argument("--out-csv", required=False, dest="output_csv", help="Path to save the output CSV file")
    args = parser.parse_args()
    
    run_pipeline(args.csv_in, args.github, args.config, args.output_json, args.output_csv)