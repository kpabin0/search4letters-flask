def search4vowels(phrase: str) -> set:
    """Return a set of vowels found in phrase"""
    return set('aeiou').intersection(set(phrase))

def search4letters(phrase: str, letters: str) -> set:
    """Return a set of letters found in phrase"""
    return set(letters).intersection(set(phrase))