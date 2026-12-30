import platform
import subprocess
import sys


def get_system_uptime():
    """Get system uptime based on the operating system."""
    system = platform.system()

    try:
        if system == "Windows":
            command = [
                "powershell",
                "-NoProfile",
                "-Command",
                "(Get-Date) - (Get-CimInstance Win32_OperatingSystem).LastBootUpTime"
            ]

        elif system == "Linux":
            command = ["uptime", "-p"]

        elif system == "Darwin":
            command = ["uptime"]

        else:
            return f"Unsupported operating system: {system}"

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10,
            check=True
        )

        return result.stdout.strip()

    except subprocess.TimeoutExpired:
        return "Error: Command timed out."

    except subprocess.CalledProcessError as error:
        return f"Error executing command: {error}"

    except FileNotFoundError:
        return "Error: Required command not found."


def main():
    print("System Uptime Checker")
    print("---------------------")
    print(f"Operating System: {platform.system()}")
    print(f"System Uptime: {get_system_uptime()}")


if __name__ == "__main__":
    main()
