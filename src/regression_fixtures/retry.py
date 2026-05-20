def retry_schedule(attempts: int, base_seconds: int = 1, cap_seconds: int = 30) -> list[int]:
    if attempts < 0:
        raise ValueError("attempts must be non-negative")
    return [min(base_seconds * 2**attempt, cap_seconds) for attempt in range(attempts)]
