from cbm_memory.path_tracer import happy_paths, sad_paths


def test_happy_paths_simple():
    graph = {"a": ["b", "c"], "b": ["d"], "c": [], "d": []}
    paths = happy_paths(graph, "a")
    assert ["a", "b", "d"] in paths
    assert ["a", "c"] in paths


def test_happy_paths_leaf():
    graph = {"a": []}
    assert happy_paths(graph, "a") == [["a"]]


def test_happy_paths_max_depth():
    graph = {"a": ["b"], "b": ["c"], "c": ["d"], "d": []}
    paths = happy_paths(graph, "a", max_depth=2)
    assert all(len(p) <= 2 for p in paths)


def test_sad_paths_finds_error():
    graph = {"a": ["b", "c"], "b": ["err"], "c": [], "err": []}
    paths = sad_paths(graph, {"err"})
    assert any("err" in p for p in paths)
    assert any(p[-1] == "err" for p in paths)


def test_sad_paths_none():
    graph = {"a": ["b"], "b": []}
    assert sad_paths(graph, {"zzz"}) == []


def test_invalid_max_depth():
    try:
        happy_paths({"a": []}, "a", max_depth=0)
    except ValueError:
        pass
    else:
        raise AssertionError("zero max_depth accepted")
    try:
        sad_paths({"a": []}, set(), max_depth=0)
    except ValueError:
        pass
    else:
        raise AssertionError("zero max_depth accepted")
