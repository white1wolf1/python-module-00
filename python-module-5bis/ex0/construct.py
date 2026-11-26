import os
import site
import sys


def get_python_path() -> str:
    return sys.executable


def get_site_packages() -> list[str]:
    return site.getsitepackages()


def get_virtual_env_name() -> str:
    return os.path.basename(sys.prefix)


def control_for_virtual_env() -> None:
    python_path = get_python_path()
    site_packages = get_site_packages()
    virtual_env_name = get_virtual_env_name()
    if sys.prefix == sys.base_prefix:
        print("\nLABORATORY STATUS: You are working in the open\n")
        print("Current Python: ", python_path)
        print("Virtual Environment: None detected\n")
        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.")
        print("""
            To seal the laboratory, run:
            python3 -m venv lab_env
            source lab_env/bin/activate # On Unix
            lab_env\\Scripts\\activate # On Windows
        """)
        print("Then run this program again.")
    else:
        print("\nLABORATORY STATUS: The laboratory is sealed\n")
        print("Current Python: ", python_path)
        print("Environment Path:", sys.prefix)
        print("Virtual Environment: ", virtual_env_name)
        print("""SUCCESS: You are working in an isolated environment!
            Safe to install reagents without affecting
            the global system.\n""")
        print("Reagent installation path:")
        print(site_packages[0])


def main() -> int:
    control_for_virtual_env()
    return 0


if __name__ == "__main__":
    main()
