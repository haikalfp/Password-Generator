# Secure Password Generator

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.6%2B-blue.svg)

A simple, secure, and user-friendly command-line password generator written in Python.

## Features

- **Secure**: Uses Python's `secrets` module for cryptographically strong random number generation.
- **Customizable**: Choose password length and whether to include uppercase letters, numbers, and symbols.
- **Batch Generation**: Generate multiple passwords at once.
- **Save to File**: Option to save generated passwords to a text file with timestamps.
- **User Friendly**: Input validation, colored terminal output, and clear prompts.

## Project Structure

```text
Password Generator/
├── password_generator.py  # Main script
├── requirements.txt       # Dependencies
├── README.md              # Project documentation
├── LICENSE                # MIT License
└── .gitignore             # Git ignore file
```

## Prerequisites

- Python 3.6 or higher

## Installation

1.  Clone this repository or download the source code.
2.  Install the required dependencies:

    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the script using Python:

```bash
python password_generator.py
```

Follow the on-screen prompts to generate your passwords.

## Example

```text
=== Secure Password Generator ===
---------------------------------
Enter password length (min 4): 12

Select character types to include:
Include Uppercase letters (A-Z)? (y/n): y
Include Numbers (0-9)? (y/n): y
Include Symbols (@#$%)? (y/n): y

How many passwords to generate? 1

--- Generated Passwords ---
Password 1: K9!v#mP2$LqR
---------------------------

Save these passwords to a file? (y/n): n
```

## Contributing

Contributions are welcome! If you have suggestions for layout changes or new features, feel free to create a pull request or open an issue.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## License

Distributed under the MIT License. See `LICENSE` for more information.
