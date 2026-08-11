# Author: Matthew Willingham
# Date: 07/27/2026
# Description: Main page for D&D Character Manager

import sys

from PySide6.QtWidgets import QApplication
from windows.login import LogInWindow
from data.database import (
    initialize_database,
    spell_initializer,
    item_initializer,
)

def main():
    """
    Initializes the application and launches to the login window
    """

    # Creates the required database tables before the application starts
    initialize_database()
    spell_initializer()
    item_initializer()

    app = QApplication(sys.argv)

    # Displays the login window
    window = LogInWindow()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()