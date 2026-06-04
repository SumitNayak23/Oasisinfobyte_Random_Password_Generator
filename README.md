[README_PASSWORD.md](https://github.com/user-attachments/files/28600732/README_PASSWORD.md)
# Random Password Generator

A beginner-friendly Python command-line utility that generates secure random passwords based on user-selected criteria.

## Features

- Choose password length
- Include letters, numbers, and/or symbols
- Validate user input for length and options
- Generate a secure random password using Python's `random` and `string` modules

## Requirements

- Python 3.8 or later

## Usage

1. Open a terminal in the project folder.
2. Run the password generator:

```bash
python random_password_generator.py
```

3. Follow the prompts:
   - password length
   - whether to include letters
   - whether to include numbers
   - whether to include symbols

4. Your generated password will be displayed on screen.

## Example

```text
Random Password Generator
-------------------------
Enter password length (8-64): 16
Include letters? (yes/no): yes
Include numbers? (yes/no): yes
Include symbols? (yes/no): yes

Generated password: T!8fR9eB@qXa4LjP
```

## Notes

- The script enforces a minimum length of 8 and a maximum of 64 for safer passwords.
- At least one character type must be selected.
- This version is a simple command-line tool and does not include clipboard integration or GUI controls.
