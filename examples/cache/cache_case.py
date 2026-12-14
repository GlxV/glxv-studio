_MISSING = object()


def read(d, key):
    # One lookup keeps expiry from racing a separate membership check.
    value = d.get(key, _MISSING)
    if value is _MISSING:
        return False, None
    return True, value
