# Author: Matthew Willingham
# Date: 07/27/2026
# Description: Dasboard page for D&D Character Manager

from windows.profile_logout import ProfileLogout
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QDialog,
)

class DashboardWindow(QWidget):
    """
    Landing window for the user after logging, or to navigate to all other areas of the program 
    """
    def __init__(self, user_id, username):
        """
        Dashboard window initialization
        """
        super().__init__()

        self.user_id = user_id
        self.username = username

        self.setWindowTitle("D&D Character Manager - Dashboard")
        self.setFixedSize(900, 600)

        self.build_ui()

    def build_ui(self):
        """
        Creates the dashboard window user interface
        """
        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(40, 20, 40, 40)
        main_layout.setSpacing(0)

        # ------------- Header -------------

        header_layout = QHBoxLayout()

        left_spacer = QWidget()
        left_spacer.setFixedSize(75, 60)

        title = QLabel("Dashboard")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            font-size: 32px;
            font-weight: bold;
        """)

        self.profile_button = QPushButton("Profile\nIcon")
        self.profile_button.setFixedSize(65, 65)
        self.profile_button.clicked.connect(self.open_profile)

        header_layout.addWidget(left_spacer)
        header_layout.addStretch()
        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.profile_button)

        main_layout.addLayout(header_layout)
        main_layout.addSpacing(140)

        # ------------- Buttons -------------

        button_layout = QHBoxLayout()
        button_layout.setSpacing(90)

        self.characters_button = QPushButton("Characters")
        self.characters_button.clicked.connect(self.open_characters)

        self.spells_button = QPushButton("Spells")
        self.spells_button.clicked.connect(self.open_spells)

        self.items_button = QPushButton("Items")
        self.items_button.clicked.connect(self.open_items)

        self.homebrew_button = QPushButton("Homebrew")
        self.homebrew_button.clicked.connect(self.open_homebrew)

        # List of all dashboard buttons
        dashboard_buttons = [
            self.characters_button,
            self.spells_button,
            self.items_button,
            self.homebrew_button,
        ]

        for button in dashboard_buttons:
            button.setFixedSize(145, 135)
            button_layout.addWidget(button)

        main_layout.addLayout(button_layout)
        main_layout.addStretch()

        # ------------- Description -------------

        description = QLabel("Select a button to get started!")
        description.setAlignment(Qt.AlignCenter)

        description.setStyleSheet("""
            font-size: 23px;
            font-weight: bold;
        """)

        main_layout.addWidget(description)
        main_layout.addSpacing(40)

        self.setLayout(main_layout)

        # ------------- Styling -------------

        self.setStyleSheet("""
            QWidget {
                background-color: #d9d9d9;
                font-size: 18px;
            }

            QPushButton {
                background-color: white;
                border: 2px solid #888888;
                border-radius: 2px;
            }

            QPushButton:hover {
                background-color: #eeeeee;
            }

            QPushButton:pressed {
                background-color: #cccccc;
            }
        """)

        self.profile_button.setStyleSheet("""
            QPushButton {
                background-color: white;
                border: 2px solid #777777;
                border-radius: 32px;
                font-size: 11px;
            }

            QPushButton:hover {
                background-color: #eeeeee;
            }

            QPushButton:pressed {
                background-color: #cccccc;
            }
        """)

    def open_profile(self):
        """
        Opens the profile and logout dialog box
        """
        profile_logout = ProfileLogout(self.user_id, self.username, self)

        profile_logout.logout_button.clicked.connect(
            profile_logout.accept
        )

        result = profile_logout.exec()

        # Accepting logs the user out
        if result == QDialog.Accepted:
            self.logout()

    def logout(self):
        """
        Returns to the login screen, logging the user out
        """
        from windows.login import LogInWindow

        self.login_window = LogInWindow()
        self.login_window.show()

        self.close()

    def open_characters(self):
        """
        Opens the character manager window (characters.py)
        """
        from windows.characters import CharactersWindow

        self.characters_window = CharactersWindow(
            self.user_id,
            self.username
        )

        self.characters_window.show()
        self.close()

    def open_items(self):
        """
        Opens the items window (items.py)
        """
        from windows.items import ItemsWindow

        self.items_window = ItemsWindow(
            self.user_id,
            self.username
        )

        self.items_window.show()
        self.close()

    def open_spells(self):
        """
        Opens the spells window (spells.py)
        """
        from windows.spells import SpellsWindow

        self.spells_window = SpellsWindow(
            self.user_id,
            self.username
        )

        self.spells_window.show()
        self.close()

    def open_homebrew(self):
        """
        Opens the homebrew window (homebrew.py)
        """
        from windows.homebrew import HomebrewWindow

        self.homebrew_window = HomebrewWindow(
            self.user_id,
            self.username
        )

        self.homebrew_window.show()
        self.close()