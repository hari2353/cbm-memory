"""Path tracing through a call graph (cross-pollinated from srimugunthan/my-claude-skills).

Given a call graph (caller -> callees) and an entry point, find execution
paths (happy path) and error/exception paths (sad path). Pure Python.
"""

from __future__ import annotations

from collections import deque


def happy_paths(
    call_graph: dict[str, list[str]], entry: str, *, max_depth: int = 10
) -> list[list[str]]:
    """Find all simple paths from entry following call edges, up to max_depth."""
    if max_depth < 1:
        raise ValueError("max_depth must be >= 1")
    if entry not in call_graph and entry not in {
        c for cs in call_graph.values() for c in cs
    }:
        # allow entry even if not a key (leaf)
        pass
    results: list[list[str]] = []
    visited: set[str] = {entry}
    stack: list[list[str]] = [[entry]]

    while stack:
        path = stack.pop()
        if len(path) > max_depth:
            continue
        node = path[-1]
        callees = call_graph.get(node, [])
        if not callees:
            results.append(list(path))
            continue
        pushed = False
        for callee in callees:
            if callee not in visited:
                visited.add(callee)
                stack.append(path + [callee])
                pushed = True
        if not pushed:
            results.append(list(path))
    return results


def sad_paths(
    call_graph: dict[str, list[str]], error_nodes: set[str], *, max_depth: int = 10
) -> list[list[str]]:
    """Find paths that reach an error/exception node."""
    if max_depth < 1:
        raise ValueError("max_depth must be >= 1")
    results: list[list[str]] = []
    # Find all entry points (nodes not called by anyone)
    all_callees = {c for cs in call_graph.values() for c in cs}
    entries = [n for n in call_graph if n not in all_callees] or list(call_graph.keys())

    for entry in entries:
        # BFS
        queue: deque[list[str]] = deque([[entry]])
        while queue:
            path = queue.popleft()
            if len(path) > max_depth:
                continue
            node = path[-1]
            if node in error_nodes:
                results.append(list(path))
                continue
            for callee in call_graph.get(node, []):
                if callee not in path:  # avoid cycles
                    queue.append(path + [callee])
    # dedup
    seen: set[tuple[str, ...]] = set()
    unique: list[list[str]] = []
    for p in results:
        key = tuple(p)
        if key not in seen:
            seen.add(key)
            unique.append(p)
    return unique
