"""Simple palindrome checker."""


def is_palindrome(s: str) -> bool:
    """Return True if the string reads the same forwards and backwards (case-insensitive, ignores non-alphanumeric)."""
    if not isinstance(s, str):
        return False
    normalized = "".join(c.lower() for c in s if c.isalnum())
    return normalized == normalized[::-1]


if __name__ == "__main__":
    test_cases = [
        "racecar",
        "Racecar",
        "hello",
        "a",
        "",
        "A man, a plan, a canal: Panama",
        "madam",
        "12321",
    ]
    print("Palindrome check results:")
    for value in test_cases:
        result = is_palindrome(value)
        print(f"  {value!r} -> {result}")
