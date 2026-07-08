"""
Command Handler for Nova Voice Assistant
Rule-based intent matching: takes a user command (text) and returns
a spoken response by routing it to the correct skill.
"""

import datetime
import webbrowser


class CommandHandler:
    """Maps user commands to actions using simple keyword rules."""

    def __init__(self):
        # Dictionary of intent -> keywords that trigger it.
        # Order matters: earlier intents win if multiple match.
        self.intents = {
            "greeting":  ["hello", "hi", "hey", "greetings"],
            "time":      ["time", "what time"],
            "date":      ["date", "today's date", "what day"],
            "search":    ["search for", "google", "look up"],
            "youtube":   ["youtube", "play"],
            "goodbye":   ["exit", "quit", "goodbye", "bye", "stop"],
        }

    def handle(self, command: str) -> tuple[str, bool]:
        """
        Process a command and return (response_text, should_continue).

        Args:
            command: The user's spoken/typed command.

        Returns:
            A tuple: (response to speak, whether to keep listening).
        """
        if not command:
            return ("I didn't catch that. Could you repeat?", True)

        command = command.lower().strip()
        intent = self._detect_intent(command)

        if intent == "greeting":
            return ("Hello Nadim! How can I help you today?", True)

        if intent == "time":
            now = datetime.datetime.now().strftime("%I:%M %p")
            return (f"The time is {now}.", True)

        if intent == "date":
            today = datetime.datetime.now().strftime("%A, %B %d, %Y")
            return (f"Today is {today}.", True)

        if intent == "search":
            query = self._extract_after_keyword(command, self.intents["search"])
            if query:
                webbrowser.open(f"https://www.google.com/search?q={query}")
                return (f"Searching Google for {query}.", True)
            return ("What would you like me to search for?", True)

        if intent == "youtube":
            query = self._extract_after_keyword(command, self.intents["youtube"])
            if query:
                webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
                return (f"Opening YouTube for {query}.", True)
            webbrowser.open("https://www.youtube.com")
            return ("Opening YouTube.", True)

        if intent == "goodbye":
            return ("Goodbye Nadim. Have a great day!", False)

        return ("Sorry, I don't know how to do that yet.", True)

    def _detect_intent(self, command: str) -> str | None:
        """Return the first matching intent name, or None."""
        for intent_name, keywords in self.intents.items():
            if any(keyword in command for keyword in keywords):
                return intent_name
        return None

    def _extract_after_keyword(self, command: str, keywords: list) -> str:
        """Extract the text that comes after a trigger keyword."""
        for keyword in keywords:
            if keyword in command:
                return command.split(keyword, 1)[1].strip()
        return ""


# Self-test
if __name__ == "__main__":
    handler = CommandHandler()
    test_commands = [
        "hello",
        "what's the time",
        "today's date",
        "search for python tutorials",
        "goodbye",
    ]
    for cmd in test_commands:
        response, keep_going = handler.handle(cmd)
        print(f"You: {cmd}")
        print(f"Nova: {response}\n")