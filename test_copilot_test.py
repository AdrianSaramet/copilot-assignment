import subprocess
import unittest
from unittest.mock import patch

import copilot_test


class GetSystemUptimeTests(unittest.TestCase):
    @patch("copilot_test.platform.system", return_value="Linux")
    @patch("copilot_test.subprocess.run")
    def test_successful_output(self, run, _system):
        run.return_value.stdout = "  up 3 hours\n"

        result = copilot_test.get_system_uptime()

        self.assertEqual(result.uptime, "up 3 hours")
        self.assertIsNone(result.error)

    @patch("copilot_test.platform.system", return_value="Linux")
    @patch("copilot_test.subprocess.run")
    def test_empty_output_is_an_error(self, run, _system):
        run.return_value.stdout = ""

        result = copilot_test.get_system_uptime()

        self.assertIsNone(result.uptime)
        self.assertEqual(result.error, "Command returned no uptime output.")

    @patch("copilot_test.platform.system", return_value="Linux")
    @patch("copilot_test.subprocess.run")
    def test_called_process_error_includes_stderr(self, run, _system):
        run.side_effect = subprocess.CalledProcessError(
            1,
            ["uptime", "-p"],
            stderr="uptime is unavailable",
        )

        result = copilot_test.get_system_uptime()

        self.assertIsNone(result.uptime)
        self.assertIn("uptime is unavailable", result.error)

    @patch("copilot_test.platform.system", return_value="Plan9")
    def test_unsupported_platform_is_structured(self, _system):
        result = copilot_test.get_system_uptime()

        self.assertIsNone(result.uptime)
        self.assertIn("Unsupported operating system", result.error)


if __name__ == "__main__":
    unittest.main()
