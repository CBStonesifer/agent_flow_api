from pathlib import Path

import aiofiles

_file_cache: dict[str, str] = {}


async def load_ontology(use_cache: bool = True) -> str:
    cache_key = "ontology"

    if use_cache and cache_key in _file_cache:
        return _file_cache[cache_key]

    ontology_path = Path(__file__).parent.parent / "agent_flow" / "ontology.ttl"

    if not ontology_path.exists():
        raise FileNotFoundError(f"Ontology file not found: {ontology_path}")

    async with aiofiles.open(ontology_path, mode="r") as f:
        content = await f.read()

    if use_cache:
        _file_cache[cache_key] = content

    return content


def clear_cache(key: str | None = None) -> None:
    if key is None:
        _file_cache.clear()
    else:
        _file_cache.pop(key, None)


async def get_ontology_context() -> str:
    ontology = await load_ontology()
    return f""" <ontology>
                    {ontology}
                </ontology>
            """