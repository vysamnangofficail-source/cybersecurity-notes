"""Password strength checker (STARTER — you complete the TODOs).

Goal: score a password and explain why.
Never store or log real passwords. Test with fake ones.
"""
import getpass


def check_password(pw: str) -> tuple[int, list[str]]:
    """Return (score 0-5, list of feedback messages)."""
    score = 0
    feedback = []

    # TODO 1: length rule (e.g. >= 12 gives a point, else add feedback)
    # TODO 2: contains lowercase AND uppercase
    # TODO 3: contains digits
    # TODO 4: contains symbols
    # TODO 5: not in a small list of common passwords (make your own list)

    return score, feedback


def main():
    pw = getpass.getpass("Enter a TEST password: ")
    score, feedback = check_password(pw)
    print(f"Score: {score}/5")
    for msg in feedback:
        print("-", msg)


if __name__ == "__main__":
    main()
