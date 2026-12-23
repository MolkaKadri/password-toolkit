from __future__ import annotations

from checker import evaluate_password, progress_bar
from generator import generate_password


def ask_yes_no(prompt: str, default: bool = True) -> bool:
    """Prompt for a yes/no response with a default value."""
    suffix = "[Y/n]" if default else "[y/N]"
    while True:
        answer = input(f"{prompt} {suffix}: ").strip().lower()
        if answer == "":
            return default
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("  Please enter y or n.")


def read_int(prompt: str, default: int, min_val: int, max_val: int) -> int:
    """Prompt for an integer inside [min_val, max_val] with a default."""
    while True:
        raw = input(f"{prompt} [default {default}]: ").strip()
        if raw == "":
            return default
        try:
            value = int(raw)
        except ValueError:
            print("  Please enter a valid number.")
            continue
        if min_val <= value <= max_val:
            return value
        print(f"  Please enter a number between {min_val} and {max_val}.")


def handle_generate() -> None:
    print("\n--- Generate Password ---")
    length = read_int("Length (4-128)", default=16, min_val=4, max_val=128)
    count = read_int("How many passwords (1-10)", default=1, min_val=1, max_val=10)

    use_upper = ask_yes_no("Include uppercase (A-Z)?", default=True)
    use_lower = ask_yes_no("Include lowercase (a-z)?", default=True)
    use_digits = ask_yes_no("Include digits (0-9)?", default=True)
    use_symbols = ask_yes_no("Include symbols (!@#$...)?", default=True)

    try:
        for idx in range(1, count + 1):
            pwd = generate_password(
                length=length,
                use_upper=use_upper,
                use_lower=use_lower,
                use_digits=use_digits,
                use_symbols=use_symbols,
            )
            label = f"[{idx}/{count}] " if count > 1 else ""
            print(f"\n  {label}Password : {pwd}")
    except ValueError as err:
        print(f"  Error: {err}")


def handle_check() -> None:
    print("\n--- Check Password Strength ---")
    while True:
        password = input("Enter password to check: ")
        if password.strip() != "":
            break
        print("  Please enter a non-empty password.")

    result = evaluate_password(password)
    print("\n  --- Strength Report ---")
    print(f"  Strength : {result['level']} {progress_bar(result['score'])}")
    print(f"  Entropy  : {result['entropy']} bits")
    if result["patterns"]:
        print("  Alerts   : " + ", ".join(result["patterns"]))
    else:
        print("  Alerts   : No weak pattern detected")


def main() -> None:
    print("=" * 42)
    print("   Password Toolkit (Generator & Checker)")
    print("=" * 42)

    while True:
        print("\nChoose an option:")
        print("  1. Generate strong password(s)")
        print("  2. Check password strength")
        print("  3. Exit")

        choice = input("\n> ").strip()
        if choice == "1":
            handle_generate()
        elif choice == "2":
            handle_check()
        elif choice == "3":
            print("\nGoodbye!")
            break
        else:
            print("  Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
