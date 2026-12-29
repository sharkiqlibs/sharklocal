"""Mapping loader utilities for REST and MQTT transport configurations."""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import List, Optional, Union

import yaml

from ..exceptions import MappingNotFoundError
from .base import MQTTMappingConfig, RESTMappingConfig

_BUILTIN_REST_DIR = Path(__file__).parent / "rest"
_BUILTIN_MQTT_DIR = Path(__file__).parent / "mqtt"


def _search_dirs(
    builtin_dir: Path,
    search_paths: Optional[List[Union[str, Path]]] = None,
) -> List[Path]:
    return [builtin_dir, *[Path(p) for p in (search_paths or [])]]


async def _is_file(path: Path) -> bool:
    return await asyncio.to_thread(path.is_file)


async def _is_dir(path: Path) -> bool:
    return await asyncio.to_thread(path.is_dir)


async def _glob_yaml(path: Path) -> List[Path]:
    return await asyncio.to_thread(lambda: list(path.glob("*.yaml")))


async def _load_yaml(path: Path) -> dict:
    return await asyncio.to_thread(lambda: yaml.safe_load(path.read_text()))


async def load_rest_mapping(
    name: str,
    search_paths: Optional[List[Union[str, Path]]] = None,
) -> RESTMappingConfig:
    """Load a REST mapping by name.

    Searches the built-in mappings directory first, then any additional
    paths provided in *search_paths*.

    Args:
        name: Mapping filename stem (e.g. ``"sharkiq_v1"``).
        search_paths: Optional list of additional directories to search.

    Raises:
        MappingNotFoundError: If no matching YAML file is found.
    """
    for directory in _search_dirs(_BUILTIN_REST_DIR, search_paths):
        candidate = directory / f"{name}.yaml"
        if await _is_file(candidate):
            data = await _load_yaml(candidate)
            return RESTMappingConfig.from_dict(data)
    raise MappingNotFoundError(
        f"REST mapping '{name}' not found. "
        f"Available built-in mappings: {await list_rest_mappings()}"
    )


async def load_mqtt_mapping(
    name: str,
    search_paths: Optional[List[Union[str, Path]]] = None,
) -> MQTTMappingConfig:
    """Load an MQTT mapping by name.

    Searches the built-in mappings directory first, then any additional
    paths provided in *search_paths*.

    Args:
        name: Mapping filename stem (e.g. ``"sharkiq_v1"``).
        search_paths: Optional list of additional directories to search.

    Raises:
        MappingNotFoundError: If no matching YAML file is found.
    """
    for directory in _search_dirs(_BUILTIN_MQTT_DIR, search_paths):
        candidate = directory / f"{name}.yaml"
        if await _is_file(candidate):
            data = await _load_yaml(candidate)
            return MQTTMappingConfig.from_dict(data)
    raise MappingNotFoundError(
        f"MQTT mapping '{name}' not found. "
        f"Available built-in mappings: {await list_mqtt_mappings()}"
    )


async def list_rest_mappings(
    search_paths: Optional[List[Union[str, Path]]] = None,
) -> List[str]:
    """Return names of all available REST mappings."""
    names: set[str] = set()
    for directory in _search_dirs(_BUILTIN_REST_DIR, search_paths):
        if await _is_dir(directory):
            names.update(p.stem for p in await _glob_yaml(directory))
    return sorted(names)


async def list_mqtt_mappings(
    search_paths: Optional[List[Union[str, Path]]] = None,
) -> List[str]:
    """Return names of all available MQTT mappings."""
    names: set[str] = set()
    for directory in _search_dirs(_BUILTIN_MQTT_DIR, search_paths):
        if await _is_dir(directory):
            names.update(p.stem for p in await _glob_yaml(directory))
    return sorted(names)
