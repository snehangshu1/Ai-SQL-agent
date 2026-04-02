def grade(expected, result):
    if result == expected:
        return 1.0
    elif len(result) > 0:
        return 0.5
    else:
        return 0.0