from typing import Dict, Optional

# Simple in-memory store for environmental data for Phase 2
_store: list[Dict] = []


def store_record(record: Dict) -> None:
    _store.append(record)


def get_latest() -> Optional[Dict]:
    if not _store:
        return None
    return _store[-1]
