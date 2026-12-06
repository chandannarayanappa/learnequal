"""Validation for bounded, local scenario files."""
def rows(data, key):
    if not isinstance(data, dict) or not isinstance(data.get(key), list):
        raise ValueError(f"{key} must be an array")
    result = data[key]
    if len(result) > 300 or any(not isinstance(row, dict) for row in result):
        raise ValueError(f"{key} must contain at most 300 objects")
    return result


def label(row, key):
    value = row.get(key)
    if not isinstance(value, str) or not value.strip() or len(value) > 120:
        raise ValueError(f"{key} must be nonempty text of at most 120 characters")
    return value.strip()


def number(row, key, low=0, high=1_000_000):
    value = row.get(key)
    if type(value) not in (int, float) or not low <= value <= high:
        raise ValueError(f"{key} must be a number between {low} and {high}")
    return value


def integer(row, key, low=0, high=1_000_000):
    value = number(row, key, low, high)
    if type(value) is not int:
        raise ValueError(f"{key} must be an integer")
    return value
