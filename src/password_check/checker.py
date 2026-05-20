import csv
from collections import Counter, defaultdict
from typing import Dict, Iterable, List, Tuple


class PasswordChecker:
    """Detect passwords reused many times per user.

    Input rows are iterables of (user_id, account, password).
    """

    def __init__(self, rows: Iterable[Tuple[str, str, str]]):
        # rows may be generator; we'll build structure mapping user->list of passwords
        self._user_passwords: Dict[str, List[str]] = defaultdict(list)
        for user_id, account, password in rows:
            self._user_passwords[user_id].append(password)

    @classmethod
    def from_csv(cls, path: str) -> "PasswordChecker":
        with open(path, newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            # allow header row if present
            first = next(reader, None)
            if first is None:
                return cls([])
            # detect header
            header = [h.strip().lower() for h in first]
            if header[:3] == ['user_id', 'account', 'password']:
                rows = ((r[0], r[1], r[2]) for r in reader if len(r) >= 3)
            else:
                # treat first as data
                rows = ([first[0], first[1], first[2]] for first in [first])
                # chain with remaining
                rows = (tuple(x) for x in list(rows) + [tuple(r[:3]) for r in reader if len(r) >= 3])
            return cls(rows)

    def reused_passwords_for_user(self, user_id: str, threshold: int = 2) -> Dict[str, int]:
        """Return passwords used at least `threshold` times for the given user."""
        pw_list = self._user_passwords.get(user_id, [])
        counts = Counter(pw_list)
        return {pw: cnt for pw, cnt in counts.items() if cnt >= threshold}

    def report_all(self, threshold: int = 2) -> Dict[str, Dict[str, int]]:
        """Return mapping user_id -> {password: count} for passwords over threshold."""
        out = {}
        for user_id in self._user_passwords:
            reused = self.reused_passwords_for_user(user_id, threshold)
            if reused:
                out[user_id] = reused
        return out
