"""Copy text to the system clipboard using the platform's own command line tool."""

import shutil
import subprocess
import sys


def copy_to_clipboard(text: str) -> bool:
    """Return True if the text was handed to a clipboard tool successfully."""
    if sys.platform == "win32":
        command, payload = ["clip"], b"\xff\xfe" + text.encode("utf-16-le")  # UTF-16 with BOM
    elif sys.platform == "darwin":
        command, payload = ["pbcopy"], text.encode("utf-8")
    elif shutil.which("wl-copy"):
        command, payload = ["wl-copy"], text.encode("utf-8")
    elif shutil.which("xclip"):
        command, payload = ["xclip", "-selection", "clipboard"], text.encode("utf-8")
    else:
        return False

    try:
        return subprocess.run(command, input=payload, check=False).returncode == 0
    except OSError:
        return False
