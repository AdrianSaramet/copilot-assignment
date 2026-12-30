import platform
import subprocess
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class UptimeResult:
    uptime: Optional[str] = None
    error: Optional[str] = None


def get_system_uptime(timeout: float = 10) -> UptimeResult:
    """Get system uptime based on the operating system."""
    system = platform.system()

    if system == "Windows":
        command = [
            "powershell",
            "-NoProfile",
            "-NonInteractive",
            "-Command",
            "(Get-Date) - (Get-CimInstance Win32_OperatingSystem).LastBootUpTime"
        ]
    elif system == "Linux":
        command = ["uptime", "-p"]
    elif system == "Darwin":
        command = ["uptime"]
    else:
        return UptimeResult(error=f"Unsupported operating system: {system}")

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=True,
            shell=False,
        )

        uptime = result.stdout.strip()
        if not uptime:
            return UptimeResult(error="Command returned no uptime output.")
        return UptimeResult(uptime=uptime)

    except subprocess.TimeoutExpired:
        return UptimeResult(error="Command timed out.")

    except subprocess.CalledProcessError as error:
        detail = error.stderr.strip() if isinstance(error.stderr, str) else ""
        message = "Command exited with a non-zero status."
        if detail:
            message = f"{message} {detail}"
        return UptimeResult(error=message)

    except FileNotFoundError:
        return UptimeResult(error="Required command was not found.")

    except (OSError, subprocess.SubprocessError) as error:
        return UptimeResult(error=f"Unable to execute uptime command: {error}")


def main():
    result = get_system_uptime()
    print("System Uptime Checker")
    print("---------------------")
    print(f"Operating System: {platform.system()}")
    print(f"System Uptime: {result.uptime if result.uptime else result.error}")


if __name__ == "__main__":
    main()
