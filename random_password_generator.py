import random
import string


def get_int(prompt: str, min_value: int, max_value: int) -> int:
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if value < min_value or value > max_value:
            print(f"Please enter a value between {min_value} and {max_value}.")
            continue

        return value


def get_yes_no(prompt: str) -> bool:
    while True:
        response = input(prompt).strip().lower()
        if response in {"y", "yes"}:
            return True
        if response in {"n", "no"}:
            return False
        print("Please answer with 'yes' or 'no'.")


def build_charset(include_letters: bool, include_numbers: bool, include_symbols: bool) -> str:
    charset = ""
    if include_letters:
        charset += string.ascii_letters
    if include_numbers:
        charset += string.digits
    if include_symbols:
        charset += string.punctuation
    return charset


def generate_password(length: int, charset: str) -> str:
    return ''.join(random.choice(charset) for _ in range(length))


def main() -> None:
    print("Random Password Generator")
    print("-------------------------")

    length = get_int("Enter password length (8-64): ", 8, 64)
    include_letters = get_yes_no("Include letters? (yes/no): ")
    include_numbers = get_yes_no("Include numbers? (yes/no): ")
    include_symbols = get_yes_no("Include symbols? (yes/no): ")

    charset = build_charset(include_letters, include_numbers, include_symbols)
    if not charset:
        print("You must include at least one character type.")
        return

    password = generate_password(length, charset)
    print(f"\nGenerated password: {password}")


if __name__ == "__main__":
    main()
