from validation import integer, label, rows


def flag(row, key):
    value = row.get(key)
    if type(value) is not bool:
        raise ValueError(f"{key} must be true or false")
    return value


def analyze(data):
    catalog = rows(data, "resources")
    filters = data.get("filters")
    if not isinstance(filters, dict):
        raise ValueError("filters must be an object")
    language = label(filters, "language").casefold()
    format_name = label(filters, "format").casefold()
    offline_only = flag(filters, "offline_only")
    duration = integer(filters, "max_minutes", low=1)
    matches = []
    for row in catalog:
        title = label(row, "title")
        lang = label(row, "language")
        media = label(row, "format")
        offline = flag(row, "offline")
        minutes = integer(row, "minutes", low=1)
        if (language == lang.casefold() and format_name == media.casefold()
                and (offline or not offline_only) and minutes <= duration):
            matches.append({"Title": title, "Language": lang, "Format": media,
                            "Offline": "Yes" if offline else "No", "Minutes": minutes})
    return sorted(matches, key=lambda item: (item["Minutes"], item["Title"].casefold()))
