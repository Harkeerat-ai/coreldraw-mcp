"""COM connection management for CorelDRAW automation.

CorelDRAW only exposes automation through COM, which is only available on
Windows. The connection is established lazily so that the rest of this
package can be imported (and unit tested) on any platform; the COM call
only happens the first time a tool actually needs the running application.
"""

from __future__ import annotations

import sys
import threading
from typing import Any

_APP_PROGID = "CorelDRAW.Application"


class CorelDrawNotAvailableError(RuntimeError):
    """Raised when CorelDRAW cannot be reached via COM automation."""


class CorelDrawConnection:
    """Lazily connects to a running (or newly launched) CorelDRAW instance."""

    def __init__(self) -> None:
        self._app: Any = None
        self._lock = threading.Lock()

    def _dispatch(self) -> Any:
        if sys.platform != "win32":
            raise CorelDrawNotAvailableError(
                "CorelDRAW automation requires Windows with pywin32 installed."
            )

        try:
            import win32com.client
        except ImportError as exc:
            raise CorelDrawNotAvailableError(
                "pywin32 is required to automate CorelDRAW. "
                "Install it with 'pip install pywin32'."
            ) from exc

        try:
            return win32com.client.GetActiveObject(_APP_PROGID)
        except Exception:
            pass

        try:
            return win32com.client.gencache.EnsureDispatch(_APP_PROGID)
        except Exception as exc:
            raise CorelDrawNotAvailableError(
                f"Could not connect to or launch CorelDRAW: {exc}"
            ) from exc

    @property
    def app(self) -> Any:
        """Return a live CorelDRAW Application COM object, (re)connecting as needed."""
        with self._lock:
            if self._app is not None:
                try:
                    self._app.Version  # probe that the COM object is still alive
                except Exception:
                    self._app = None
            if self._app is None:
                self._app = self._dispatch()
            return self._app

    def reset(self) -> None:
        """Drop the cached COM reference, forcing a reconnect on next use."""
        with self._lock:
            self._app = None


connection = CorelDrawConnection()
