import argparse
from .checker import PasswordChecker


def main(argv=None):
    parser = argparse.ArgumentParser(description="Detect reused passwords per user")
    parser.add_argument("--input", "-i", required=True, help="CSV file with user_id,account,password")
    parser.add_argument("--threshold", "-t", type=int, default=2, help="Minimum times a password must appear to flag")
    args = parser.parse_args(argv)

    checker = PasswordChecker.from_csv(args.input)
    report = checker.report_all(threshold=args.threshold)
    if not report:
        print("No reused passwords found with threshold=", args.threshold)
        return
    for user_id, pw_map in report.items():
        print(f"User: {user_id}")
        for pw, cnt in pw_map.items():
            print(f"  password: {pw!r} — used {cnt} times")


if __name__ == "__main__":
    main()
