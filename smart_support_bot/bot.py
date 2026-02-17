import re

class SmartSupportBot:

    def detect_error(self, log_text):
        """
        Detects system errors using regex patterns.
        """

        patterns = {
            "DNS Error": r"dns",
            "Authentication Failure": r"access denied",
            "Timeout": r"timeout",
            "Disk Error": r"disk"
        }

        for error, pattern in patterns.items():
            if re.search(pattern, log_text.lower()):
                return error

        return "Unknown Issue"

    def suggest_solution(self, error):
        """
        Maps detected error to solution.
        """

        solutions = {
            "DNS Error": "Flush DNS and restart router.",
            "Authentication Failure": "Reset credentials.",
            "Timeout": "Check firewall.",
            "Disk Error": "Free disk space.",
            "Unknown Issue": "Escalate to Level 2 support."
        }

        return solutions[error]