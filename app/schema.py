def exclude_views(endpoints):
    filtered = []
    for path, path_regex, method, callback in endpoints:
        if "/collections/" in path:
            continue

        filtered.append((path, path_regex, method, callback))
    return filtered
