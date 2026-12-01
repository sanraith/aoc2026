"""Copy text to the system clipboard."""

import pyperclip


def copy_to_clipboard(text: str) -> bool:
    """Return True if the text was copied to the clipboard."""
    try:
        pyperclip.copy(text)
    except pyperclip.PyperclipException:
        return False
    return True
