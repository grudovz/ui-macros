"""Focus Microsoft Teams, put the cursor in its search box (Ctrl+E), and open
Dragon's Dictation Box (Ctrl+J), ready to dictate a question for Copilot.

The rest - transferring the dictated text into the search box and asking
Copilot - is done by hand after dictating.

Both keys go out via automation.send_hotkey_raw: confirmed live
(2026-12-21) that Teams ignores Ctrl+E and Dragon ignores Ctrl+J when sent
via automation.send_hotkey, even with Teams already in front."""

import time

import automation

TEAMS_TITLE_RE = ".*Microsoft Teams.*"


def teams_search_copilot():
    """Focus Teams (bringing it to front, launching if needed), focus its
    search box via Ctrl+E, then open Dragon's Dictation Box via Ctrl+J."""
    automation.focus_window(TEAMS_TITLE_RE)
    automation.send_hotkey_raw("ctrl", "e")
    time.sleep(0.5)
    automation.send_hotkey_raw("ctrl", "j")
