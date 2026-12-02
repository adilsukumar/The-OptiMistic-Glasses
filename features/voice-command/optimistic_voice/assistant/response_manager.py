"""Formats natural spoken responses and display strings for every command."""

from __future__ import annotations

import random

from optimistic_voice.assistant.intent_classifier import IntentType, ParsedCommand

ORDINAL_WORDS = {
    1: "first",
    2: "second",
    3: "third",
    4: "fourth",
    5: "fifth",
}


def _say(*options: str) -> str:
    """Pick one of several natural phrasings so replies don't sound canned."""
    return random.choice(options)


def _nice_name(name: str) -> str:
    special = {"youtube": "YouTube", "chatgpt": "ChatGPT", "gmail": "Gmail", "github": "GitHub",
               "linkedin": "LinkedIn", "whatsapp": "WhatsApp", "netflix": "Netflix"}
    return special.get(name.lower().strip(), name.strip().title())


class ResponseManager:
    """Generates natural spoken and visual responses for commands and outcomes."""

    @staticmethod
    def format_type_speech(text: str) -> str:
        # Speak "YouTube dot com" naturally while keeping typed text exact
        spoken = text.replace(".", " dot ")
        spoken = " ".join(spoken.split())
        return f"Typing {spoken}."

    def pre_execution_message(self, cmd: ParsedCommand) -> str:
        intent = cmd.intent
        p = cmd.params
        if intent == IntentType.OPEN_WEBSITE:
            name = p.get("name", "website").title()
            if name.lower() == "youtube":
                name = "YouTube"
            elif name.lower() == "chatgpt":
                name = "ChatGPT"
            elif name.lower() == "gmail":
                name = "Gmail"
            return f"Opening {name}."
        if intent == IntentType.TYPE_TEXT:
            return self.format_type_speech(p.get("text", ""))
        if intent == IntentType.OPEN_APPLICATION:
            return f"Opening {p.get('display_name', p.get('app', 'application')).title()}."
        if intent == IntentType.YOUTUBE_SEARCH:
            return f"Searching for {p.get('query', '')}."
        if intent == IntentType.YOUTUBE_SELECT_VIDEO:
            idx = int(p.get("index", 1))
            ordinal = ORDINAL_WORDS.get(idx, f"number {idx}")
            return f"Selecting the {ordinal} video."
        if intent == IntentType.YOUTUBE_PLAY:
            return "Playing the video."
        if intent == IntentType.YOUTUBE_PAUSE:
            return "Pausing the video."
        if intent == IntentType.YOUTUBE_RESUME:
            return "Resuming the video."
        if intent == IntentType.YOUTUBE_NEXT_PAGE:
            return "Going to the next page."
        if intent == IntentType.YOUTUBE_BACK_TO_RESULTS:
            return "Going back to search results."
        if intent == IntentType.BROWSER_BACK:
            return "Going back."
        if intent == IntentType.SCROLL:
            direction = p.get("direction", "down")
            return f"Scrolling {direction}."
        if intent == IntentType.VOLUME:
            action = p.get("action", "up")
            return {
                "up": "Increasing volume.",
                "down": "Decreasing volume.",
                "mute": "Muting audio.",
                "unmute": "Unmuting audio.",
            }.get(action, "Adjusting volume.")
        if intent == IntentType.LLM_QUERY:
            return ""
        if intent == IntentType.DESKTOP_ACTION:
            action = p.get("action", "")
            mapping = {
                "minimize_window": "Minimizing the current window.",
                "maximize_window": "Maximizing the current window.",
                "close_window": "Closing the current window.",
                "switch_application": "Switching application.",
                "show_desktop": "Opening desktop.",
                "press_enter": "Pressing Enter.",
                "press_escape": "Pressing Escape.",
                "press_backspace": "Pressing Backspace.",
                "copy": "Copying selected text.",
                "paste": "Pasting copied text.",
                "select_all": "Selecting all.",
            }
            return mapping.get(action, "Executing desktop action.")
        return "Processing command."

    @staticmethod
    def success_message(cmd: ParsedCommand, fallback: str) -> str:
        """What to say once a command has worked: short, warm, a little varied."""
        intent, p = cmd.intent, cmd.params
        if intent in (IntentType.OPEN_APPLICATION, IntentType.OPEN_WEBSITE):
            name = p.get("display_name") or p.get("name") or p.get("app")
            if name:
                n = _nice_name(name)
                return _say(f"Sure, {n} is open.", f"There you go, {n}'s up.",
                            f"Done. I've opened {n}.", f"Okay, {n} is ready for you.")
        if intent == IntentType.TYPE_TEXT:
            return _say("Done, I've typed that.", "Typed it for you.", "All typed.")
        if intent == IntentType.YOUTUBE_SEARCH:
            q = p.get("query", "")
            return _say(f"Here's what I found for {q}.", f"Okay, these are the results for {q}.")
        if intent == IntentType.YOUTUBE_SELECT_VIDEO:
            return _say("Playing that one for you.", "Here it is.", "Okay, starting that video.")
        if intent in (IntentType.YOUTUBE_PLAY, IntentType.YOUTUBE_RESUME):
            return _say("Playing.", "And we're back.", "Okay, it's playing.")
        if intent == IntentType.YOUTUBE_PAUSE:
            return _say("Paused.", "Okay, I've paused it.", "Paused it for you.")
        if intent == IntentType.SCROLL:
            return _say(f"Scrolled {p.get('direction', 'down')}.", "There you go.")
        if intent == IntentType.VOLUME:
            return {"up": "Turned it up.", "down": "Turned it down.", "mute": "Muted.",
                    "unmute": "Sound's back on."}.get(p.get("action", ""), "Volume adjusted.")
        if intent == IntentType.DESKTOP_ACTION:
            return {
                "minimize_window": "Minimized it.", "maximize_window": "Made it full size.",
                "close_window": "Closed it.", "switch_application": "Switched over.",
                "show_desktop": "Here's your desktop.", "press_enter": "Done.",
                "press_escape": "Done.", "press_backspace": "Done.",
                "copy": "Copied.", "paste": "Pasted.", "select_all": "Selected everything.",
            }.get(p.get("action", ""), "Done.")
        return fallback

    def failure_message(self, cmd: ParsedCommand, reason: str = "") -> str:
        if cmd.intent == IntentType.OPEN_WEBSITE:
            name = _nice_name(cmd.params.get("name", "that website"))
            return _say(f"Hmm, I couldn't open {name}. Shall we try that again?",
                        f"Sorry, {name} didn't open. Could you ask me once more?")
        if reason:
            return reason
        return _say("Sorry, that didn't work. Could you try once more?",
                    "Hmm, I couldn't do that one. Want to try again?")

    @staticmethod
    def unknown_command_message() -> str:
        return _say("Sorry, I didn't catch that. Could you say it again?",
                    "Hmm, I missed that. One more time?",
                    "Sorry, could you repeat that for me?")
