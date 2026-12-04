def greet(name: str) -> str:
    """Return a greeting message for the given user."""
    return f"Hello, {name}! Welcome to Antigravity Git Demo."


def add_numbers(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b


if __name__ == "__main__":
    print(greet("Developer"))
    print(f"2 + 3 = {add_numbers(2, 3)}")
