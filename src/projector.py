def apply_projection(canonical_record: dict, config: dict) -> dict:
    """Reshapes the internal canonical record based on the runtime config."""
    projected = {}
    
    for field_rule in config.get("fields", []):
        target_path = field_rule["path"]
        source_path = field_rule.get("from", target_path) # Default to same name
        on_missing = field_rule.get("on_missing", config.get("on_missing", "null"))
        
        # Simple path resolution (e.g., "emails[0]")
        value = resolve_path(canonical_record, source_path)
        
        if value is None or value == "" or value == []:
            if on_missing == "omit":
                continue
            elif on_missing == "error":
                raise ValueError(f"Required field {source_path} is missing.")
            else:
                projected[target_path] = None
        else:
            projected[target_path] = value

    if config.get("include_confidence", False):
        projected["overall_confidence"] = canonical_record.get("overall_confidence")
        projected["provenance"] = canonical_record.get("provenance")

    return projected

def resolve_path(record: dict, path: str):
    """Basic implementation to handle paths like 'emails[0]' or 'full_name'."""
    try:
        if "[" in path and "]" in path:
            key, idx = path.replace("]", "").split("[")
            return record.get(key, [])[int(idx)]
        return record.get(path)
    except (IndexError, KeyError, TypeError):
        return None