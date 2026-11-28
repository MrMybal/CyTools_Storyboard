"""Updates tab: the application, from GitHub releases, staged and reversible."""
import threading

from imgui_bundle import imgui as native

import maintenance
from ui_common import imgui, tr


class UpdatesTab:
    def __init__(self):
        self.repo = maintenance.settings().get('tool_repository', '')
        self.thread, self.result, self.error = None, None, ''

    def start(self, function):
        if self.thread and self.thread.is_alive():
            return

        def work():
            try:
                self.result, self.error = function(), ''
            except Exception as exc:  # shown in the tab
                self.result, self.error = None, str(exc)
        self.thread = threading.Thread(target=work, daemon=True)
        self.thread.start()

    def draw(self):
        from cyinstaller_bridge import draw
        draw(tr)
