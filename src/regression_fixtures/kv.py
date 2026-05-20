def parse_key_values(raw: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for pair in raw.split(","):
        item = pair.strip()
        if not item:
            continue
        if "=" not in item:
            raise ValueError(f"invalid key-value pair: {item}")
        key, value = item.split("=", 1)
        result[key.strip()] = value.strip()
    return result
