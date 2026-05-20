from password_check.checker import PasswordChecker


def test_reused_passwords_simple():
    rows = [
        ("alice", "gmail", "pass1"),
        ("alice", "github", "pass1"),
        ("alice", "work", "pass2"),
        ("bob", "site", "qwerty"),
        ("bob", "forum", "qwerty"),
        ("bob", "other", "qwerty"),
    ]
    checker = PasswordChecker(rows)
    assert checker.reused_passwords_for_user("alice", threshold=2) == {"pass1": 2}
    assert checker.reused_passwords_for_user("bob", threshold=3) == {"qwerty": 3}
    assert checker.reused_passwords_for_user("bob", threshold=4) == {}
