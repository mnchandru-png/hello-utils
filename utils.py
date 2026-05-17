def reverse_string(s):
    """Return the reveresed version of a string."""
    return s[::-1]


def is_palindrome(s):
    """Return True if s reads the same forwards and backwards."""
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def word_count(s):
    """Return the number of words in s."""
    return len(s.split())
