# Author: Matthew Willingham
# Date: 07/27/2026
# Description: Character Manager page for D&D Character Manager

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QDialog,
    QMessageBox,
)
from windows.profile_logout import ProfileLogout
from data.database import (
    get_characters,
    save_character,
    delete_character,
)


class CharactersWindow(QWidget):
    """
    Window used to manage the logged-in user's saved characters
    """
    def __init__(self, user_id, username):
        """
        Initializes the character manager window
        """
        super().__init__()

        self.user_id = user_id
        self.username = username
        self.characters = []

        self.setWindowTitle("D&D Character Manager - Characters")
        self.setFixedSize(900, 600)

        self.build_ui()
        self.load_characters()

    def build_ui(self):
        """
        Creates the character manager user interface
        """
        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(40, 20, 40, 25)
        main_layout.setSpacing(10)

        # ------------- Header -------------

        header_layout = QHBoxLayout()

        self.back_button = QPushButton("←")
        self.back_button.setFixedSize(60, 50)
        self.back_button.clicked.connect(self.return_to_dashboard)

        title = QLabel("Character Manager")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            font-size: 32px;
            font-weight: bold;
        """)

        self.profile_button = QPushButton("Profile\nIcon")
        self.profile_button.setFixedSize(65, 65)
        self.profile_button.clicked.connect(self.open_profile)

        header_layout.addWidget(self.back_button)
        header_layout.addStretch()
        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.profile_button)

        main_layout.addLayout(header_layout)
        main_layout.addSpacing(20)

        # ------------- Saved Characters -------------

        saved_label = QLabel("Saved characters:")

        saved_label.setStyleSheet("""
            font-size: 18px;
        """)

        main_layout.addWidget(saved_label)

        # ------------- Table -------------

        self.character_table = QTableWidget()

        self.character_table.setColumnCount(5)

        self.character_table.setHorizontalHeaderLabels([
            "Name",
            "Level",
            "Race",
            "Class",
            "Subclass",
        ])

        self.character_table.setRowCount(0)

        self.character_table.setFixedHeight(115)

        self.character_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.character_table.verticalHeader().setVisible(False)

        # Allows selecting the entire row instead of a single cell
        self.character_table.setSelectionBehavior(
            QAbstractItemView.SelectRows
        )

        self.character_table.setSelectionMode(
            QAbstractItemView.SingleSelection
        )

        self.character_table.setEditTriggers(
            QAbstractItemView.NoEditTriggers
        )

        # Double-clicking opens the character_view page for the selected character
        self.character_table.cellDoubleClicked.connect(
            self.open_selected_character
        )

        main_layout.addWidget(self.character_table)

        main_layout.addStretch()

        # ------------- Description -------------

        description = QLabel()
        description.setFixedHeight(2)

        description.setStyleSheet("""
            background-color: #888888;
        """)

        main_layout.addWidget(description)
        main_layout.addSpacing(10)

        create_layout = QHBoxLayout()

        create_message = QLabel(
            "Select this button to create a character!  ------→"
        )

        create_message.setStyleSheet("""
            font-size: 17px;
        """)

        self.create_button = QPushButton("+")
        self.create_button.setFixedSize(70, 70)
        self.create_button.clicked.connect(
            self.open_character_creator
        )

        self.delete_button = QPushButton("-")
        self.delete_button.setFixedSize(70, 70)
        self.delete_button.clicked.connect(
            self.delete_selected_character
        )

        character_button_layout = QHBoxLayout()
        character_button_layout.addStretch()
        character_button_layout.addWidget(self.create_button)
        character_button_layout.addSpacing(10)
        character_button_layout.addWidget(self.delete_button)
        character_button_layout.addStretch()

        main_layout.addLayout(character_button_layout)

        self.setLayout(main_layout)

        # ------------- Styling -------------

        self.setStyleSheet("""
            QWidget {
                background-color: #d9d9d9;
                font-size: 16px;
            }

            QPushButton {
                background-color: white;
                border: 2px solid #777777;
                padding: 6px;
            }

            QPushButton:hover {
                background-color: #eeeeee;
            }

            QPushButton:pressed {
                background-color: #cccccc;
            }

            QTableWidget {
                background-color: white;
                border: 1px solid #999999;
                gridline-color: #cccccc;
                font-size: 15px;
            }

            QHeaderView::section {
                background-color: white;
                border: 1px solid #bbbbbb;
                padding: 8px;
                font-weight: bold;
            }

            QTableWidget::item {
                padding: 7px;
            }

            QTableWidget::item:selected {
                background-color: #bcbcbc;
                color: black;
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

        self.create_button.setStyleSheet("""
            QPushButton {
                background-color: #202020;
                border: none;
                border-radius: 35px;
                color: white;
                font-size: 38px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #3a3a3a;
            }

            QPushButton:pressed {
                background-color: #101010;
            }
        """)

        self.delete_button.setStyleSheet("""
            QPushButton {
                background-color: #202020;
                border: none;
                border-radius: 35px;
                color: white;
                font-size: 38px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #3a3a3a;
            }

            QPushButton:pressed {
                background-color: #101010;
            }
        """)

    # ------------- Character Table Functions-------------

    def add_character(self, character):
        """
        Saves a newly created character and refreshes the table to populate them
        """
        save_character(
            self.user_id,
            character
        )

        self.load_characters()

    def load_characters(self):
        """
        Loads all characters for the logged-in user into the table
        """
        self.characters = get_characters(
            self.user_id
        )

        self.character_table.setRowCount(0)

        # Inserts a row for each saved character
        for character in self.characters:
            row = self.character_table.rowCount()
            self.character_table.insertRow(row)

            self.character_table.setItem(
                row,
                0,
                QTableWidgetItem(character["name"])
            )

            self.character_table.setItem(
                row,
                1,
                QTableWidgetItem(str(character["level"]))
            )

            self.character_table.setItem(
                row,
                2,
                QTableWidgetItem(character["race"])
            )

            self.character_table.setItem(
                row,
                3,
                QTableWidgetItem(character["class"])
            )

            self.character_table.setItem(
                row,
                4,
                QTableWidgetItem(character["subclass"])
            )

    # ------------- Profile -------------

    def open_profile(self):
        """
        Opens the profile and logout dialog box
        """
        profile_logout = ProfileLogout(
            self.user_id,
            self.username,
            self
        )

        profile_logout.logout_button.clicked.connect(
            profile_logout.accept
        )

        result = profile_logout.exec()

        # Accepting logs the user out
        if result == QDialog.Accepted:
            self.logout()

    # ------------- Navigation -------------

    def return_to_dashboard(self):
        """
        Returns to the Dashboard window (dashboard.py)
        """
        from windows.dashboard import DashboardWindow

        self.dashboard_window = DashboardWindow(
            self.user_id,
            self.username
        )

        self.dashboard_window.show()
        self.close()

    def open_character_creator(self):
        """
        Opens the character creation window (character_create.py)
        """
        from windows.character_create import CharacterCreateWindow

        # Passed so the creator can return here after saving
        self.character_create_window = CharacterCreateWindow(
            self.username,
            self
        )

        self.character_create_window.show()

        self.hide()

    def open_selected_character(self, row, column):
        """
        Opens the character viewer for the selected character in the table
        """
        # Ignores invalid selections
        if row < 0 or row >= len(self.characters):
            return

        from windows.character_view import (
            CharacterViewWindow
        )

        # Associates character with row in table
        selected_character = self.characters[row]

        self.character_view_window = (
            CharacterViewWindow(
                self.username,
                selected_character,
                self
            )
        )

        self.character_view_window.show()
        self.hide()

    def delete_selected_character(self):
        """
        Deletes the currently selected after confirmation
        """
        selected_row = (
            self.character_table.currentRow()
        )

        # A row must be selected to be deleted. -1 is the default when nothing is selected
        if selected_row == -1:
            QMessageBox.warning(
                self,
                "No Character Selected",
                "Please select a character to delete."
            )

            return

        selected_character = (
            self.characters[selected_row]
        )

        character_name = selected_character["name"]

        # Confirmation before deleting the character
        answer = QMessageBox.question(
            self,
            "Delete Character",
            f"Are you sure you want to delete "
            f"{character_name}?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if answer != QMessageBox.Yes:
            return

        # Removes character from database
        delete_character(
            selected_character["id"],
            self.user_id
        )

        self.load_characters()

        QMessageBox.information(
            self,
            "Character Deleted",
            f"{character_name} was deleted."
        )

    def logout(self):
        """
        Returns to the login screen, logging the user out
        """
        from windows.login import LogInWindow

        self.login_window = LogInWindow()
        self.login_window.show()

        self.close()