import importlib
import sys


def check_reagent(name: str) -> bool:
    try:
        module = importlib.import_module(name)
    except ImportError:
        return False
    version = getattr(module, "__version__", "unknown")
    if name == "pandas":
        print(f"[OK] {name} ({version}) - Data manipulation ready")
    elif name == "numpy":
        print(f"[OK] {name} ({version}) - Numerical computation ready")
    return True


def print_install_help(missing: list[str]) -> None:
    print("\nSome reagents are missing:", ", ".join(missing))
    print("\nWith pip:")
    print("  python3 -m pip install -r ex0/requirements.txt")
    print("\nWith Poetry:")
    print("  poetry install")


def main() -> int:
    modules = ["pandas", "numpy"]
    print("REAGENT STATUS: Loading reagents...")
    print("Checking dependencies:")
    missing = [name for name in modules if not check_reagent(name)]
    if missing:
        print_install_help(missing)
        return 1
    print("\npip vs Poetry:")
    print(
        "requirements.txt declares what to install; "
        "pip resolves it at install time."
    )
    print(
        "pyproject.toml declares the same constraints, and Poetry "
        "pins the resolved"
    )
    print("versions in poetry.lock so every install is identical.")
    print("\nAll reagents present and accounted for.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
