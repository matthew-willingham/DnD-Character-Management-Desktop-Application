# Author: Matthew Willingham
# Date: 07/27/2026
# Description: Main page for D&D Character Manager

import sys

from PySide6.QtWidgets import QApplication
from windows.login import LogInWindow
from data.database import initialize_database

def main():

    initialize_database()   

    app = QApplication(sys.argv)

    window = LogInWindow()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()