# Python Security Scripts

Small **defensive** tools I wrote while learning Python for security.
Each script includes: what it does, how to run it, sample input/output, limits.

| Script | Purpose | Status |
|---|---|---|
| `password_strength_checker.py` | Score a password and give feedback | ⬜ |
| `log_parser.py` | Count failed logins by IP in a log file | ⬜ |

## Rules I follow
- Run only on files, systems and networks I own or am allowed to test.
- No real passwords or real log data in the repo (use fake/sample data).

## How to run
```bash
python3 password_strength_checker.py
python3 log_parser.py sample_auth.log
```
