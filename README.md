# GitHub Copilot Assignment - System Uptime Script

## Project Overview

This project demonstrates the use of GitHub Copilot to review
and improve a Python script that displays system uptime.

## GitHub Copilot Experience

I created an initial Python script named copilot_test.py
to display system uptime on Windows, Linux, and macOS.

I then used GitHub Copilot to review the script for security,
reliability, and error handling.

Prompt used:

"Review copilot_test.py and suggest improvements for security,
reliability, and error handling."

## Copilot Suggestions

GitHub Copilot recommended:

- Improving exception handling.
- Using structured results for success and failure.
- Adding subprocess timeout and explicit encoding.
- Using non-interactive PowerShell execution.
- Handling empty command output.
- Adding automated unit tests.

## Modifications Made

The script was improved by:

- Introducing a UptimeResult dataclass.
- Using subprocess.run() with shell=False.
- Adding timeout and encoding settings.
- Improving error handling.
- Adding -NonInteractive for Windows PowerShell.
- Creating test_copilot_test.py with four unit tests.

## Testing

GitHub Copilot reported that all four automated unit tests passed.

The tests covered:

1. Successful uptime retrieval.
2. Empty command output.
3. Command execution failure.
4. Unsupported operating systems.

## How to Run

Requirements:

- Python 3
- Windows, Linux, or macOS

Run the script:

python copilot_test.py

Run automated tests:

python -m unittest test_copilot_test.py

## Conclusion

GitHub Copilot helped identify potential reliability issues
and improve the script through structured error handling
and automated testing.

This assignment demonstrates how AI-assisted coding can
support software development while still requiring
human review and validation.
