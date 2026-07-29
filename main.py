# Author: Matthew Willingham
# Date: 07/27/2026
# Description: Main page for D&D Character Manager

import sys

from PySide6.QtWidgets import QApplication
from windows.login import LogInWindow

app = QApplication(sys.argv)

window = LogInWindow()
window.show()

sys.exit(app.exec())