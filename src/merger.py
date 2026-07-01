from src.schemas import CanonicalProfile, Provenance
from src.normalizers import normalize_phone, canonicalize_skill

SOURCE_WEIGHTS = {
    "recruiter_csv": 0.8,
    "github_api": 0.9
}

def merge_profiles(candidate_id: str, extractions: list) -> CanonicalProfile:
    profile = CanonicalProfile(candidate_id=candidate_id, full_name="")
    
    # Sort extractions by weight descending to allow higher trust to overwrite
    sorted_ext = sorted(extractions, key=lambda x: SOURCE_WEIGHTS.get(x["source"], 0.5), reverse=True)
    
    total_confidence = 0
    
    for ext in sorted_ext:
        source_name = ext["source"]
        data = ext["data"]
        weight = SOURCE_WEIGHTS.get(source_name, 0.5)
        total_confidence += weight

        if data.get("full_name") and not profile.full_name:
            profile.full_name = data["full_name"]
            profile.provenance.append(Provenance(field="full_name", source=source_name, method="exact_match"))
            
        if data.get("phones"):
            for p in data["phones"]:
                norm_p = normalize_phone(p)
                if norm_p not in profile.phones:
                    profile.phones.append(norm_p)
                    profile.provenance.append(Provenance(field="phones", source=source_name, method="normalized_E164"))

        if data.get("skills"):
            for s in data["skills"]:
                norm_skill = canonicalize_skill(s["name"])
                # Add if not exists
                if not any(sk["name"] == norm_skill for sk in profile.skills):
                    profile.skills.append({"name": norm_skill, "confidence": weight, "sources": [source_name]})

    # Normalize overall confidence to a 0-1 scale based on max possible weight
    profile.overall_confidence = min(1.0, total_confidence / sum(SOURCE_WEIGHTS.values()))
    return profile