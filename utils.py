# utils.py — small collection of general-purpose helper functions


def celsius_to_fahrenheit(celsius):
    # Formula: multiply by 9/5, then add 32
    return (celsius * 9 / 5) + 32


def clamp(value, min_val, max_val):
    # Keeps a number within [min_val, max_val] without if/else chains
    return max(min_val, min(value, max_val))


def is_palindrome(text):
    # Strips spaces and lowercases before comparing so "Race car" counts
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


# --- example usage (runs only when executed directly) ---
if __name__ == "__main__":
    print(celsius_to_fahrenheit(100))   # 212.0
    print(clamp(15, 0, 10))             # 10
    print(is_palindrome("Race car"))    # True
