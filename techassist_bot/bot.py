# This file contains the chatbot logic

import random

class TechAssistBot:

    def respond(self, user_input):
        """
        Determines response based on user input.
        Keyword matching simulates helpdesk troubleshooting.
        """

        user_input = user_input.lower()

        if "network" in user_input:
            return "Check cable, run ipconfig, restart router."

        elif "printer" in user_input:
            return "Restart printer, reinstall drivers."

        elif "windows" in user_input:
            return "Create bootable USB and reinstall Windows."

        elif "password" in user_input:
            return "Reset password and force change at login."

        elif "router" in user_input:
            return "Login to 192.168.1.1 and configure WiFi."

        else:
            return random.choice([
                "Please describe the issue clearly.",
                "Is this network, printer, or password related?"
            ])