# Password Reuse Detector

Small CLI tool to detect when the same password has been used multiple times within a single person's accounts (password reuse across their accounts or repeated use when rotating passwords).

Usage:

1. Prepare a CSV file with columns: user_id,account,password
2. Run the CLI:

   python -m password_check.cli --input data.csv --threshold 2

This will print passwords that were used at least `threshold` times for each user.
