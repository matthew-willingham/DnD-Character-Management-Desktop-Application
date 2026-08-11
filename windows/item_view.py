# Author: Matthew Willingham
# Date: 08/09/2026
# Description: Item viewer page for D&D Character Manager

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QTextEdit,
    QDialog,
    QInputDialog,
    QMessageBox,
)

from windows.profile_logout import ProfileLogout
from data.database import (
    get_characters,
    add_item_to_character,
)

class ItemViewWindow(QWidget):
    """
    Window used to display information for a single item
    """

    def __init__(
        self,
        user_id,
        username,
        item,
        item_manager
    ):
        super().__init__()

        self.user_id = user_id
        self.username = username
        self.item = item
        self.item_manager = item_manager

        self.setWindowTitle(
            "D&D Character Manager - Item Viewer"
        )
        self.setFixedSize(900, 600)

        self.build_ui()

    def build_ui(self):
        """
        Create the main layout and widgets
        """
        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(35, 20, 35, 25)
        main_layout.setSpacing(15)

        # ---------------- Header ----------------

        header_layout = QHBoxLayout()

        self.back_button = QPushButton("←")
        self.back_button.setFixedSize(60, 50)
        self.back_button.clicked.connect(
            self.return_to_items
        )

        self.item_name_label = QLabel(
            self.item.get(
                "name",
                "Unknown Item"
            )
        )

        self.item_name_label.setAlignment(
            Qt.AlignCenter
        )

        self.item_name_label.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            background-color: white;
            border: 2px solid #777777;
            padding: 10px;
        """)

        self.profile_button = QPushButton(
            "Profile\nIcon"
        )

        self.profile_button.setFixedSize(65, 65)
        self.profile_button.clicked.connect(self.open_profile)

        header_layout.addWidget(self.back_button)
        header_layout.addWidget(self.item_name_label, 1)
        header_layout.addWidget(self.profile_button)
        main_layout.addLayout(header_layout)

        # ---------------- Item Information ----------------

        info_layout = QFormLayout()

        info_layout.setSpacing(15)

        category_label = QLabel(
            self.item.get(
                "category",
                ""
            )
        )

        rarity_label = QLabel(
            self.item.get(
                "rarity",
                ""
            )
        )

        weight_label = QLabel(
            str(
                self.item.get(
                    "weight",
                    ""
                )
            )
        )

        value_label = QLabel(
            self.item.get(
                "value",
                ""
            )
        )

        info_layout.addRow(
            "Category:",
            category_label
        )

        info_layout.addRow(
            "Rarity:",
            rarity_label
        )

        info_layout.addRow(
            "Weight:",
            weight_label
        )

        info_layout.addRow(
            "Value:",
            value_label
        )

        # Display weapon information only for weapons
        if self.item.get("category") == "Weapon":
            info_layout.addRow(
                "Damage:",
                QLabel(
                    f'{self.item.get("damage_dice", "")} '
                    f'{self.item.get("damage_type", "")}'
                )
            )

            info_layout.addRow(
                "Properties:",
                QLabel(
                    self.item.get(
                        "properties",
                        ""
                    )
                )
            )

        main_layout.addLayout(
            info_layout
        )

        # ---------------- Description ----------------

        description_title = QLabel(
            "Description"
        )

        description_title.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
        """)

        self.description_box = QTextEdit()

        self.description_box.setReadOnly(
            True
        )

        self.description_box.setPlainText(
            self.item.get(
                "description",
                ""
            )
        )

        main_layout.addWidget(
            description_title
        )

        main_layout.addWidget(
            self.description_box
        )

        self.setLayout(
            main_layout
        )

        # ---------------- Add Item Widgets ----------------

        self.add_to_character_button = QPushButton(
            "Add to Character"
        )

        self.add_to_character_button.setFixedHeight(50)

        self.add_to_character_button.clicked.connect(
            self.add_item_to_character
        )

        main_layout.addWidget(
            self.add_to_character_button
        )

        # ---------------- Styling ----------------

        self.setStyleSheet("""
            QWidget {
                background-color: #d9d9d9;
                font-size: 17px;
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

            QTextEdit {
                background-color: white;
                border: 2px solid #888888;
                padding: 8px;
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

    # ---------------- Add Item ----------------

    def add_item_to_character(self):
        """
        Add the current item to one of the user's characters.
        """
        characters = get_characters(
            self.user_id
        )

        if not characters:
            QMessageBox.warning(
                self,
                "No Characters",
                "You do not have any characters to add an item to."
            )
            return

        character_names = [
            character["name"]
            for character in characters
        ]

        selected_name, accepted = QInputDialog.getItem(
            self,
            "Add Item",
            "Select a character:",
            character_names,
            0,
            False
        )

        if not accepted:
            return

        selected_character = next(
            character
            for character in characters
            if character["name"] == selected_name
        )

        quantity, accepted = QInputDialog.getInt(
            self,
            "Quantity",
            "How many would you like to add?",
            1,
            1,
            999
        )

        if not accepted:
            return

        add_item_to_character(
            selected_character["id"],
            self.item["id"],
            quantity
        )

        QMessageBox.information(
            self,
            "Item Added",
            f'{self.item["name"]} was added to '
            f'{selected_character["name"]}.'
        )

    # ---------------- Profile ----------------

    def open_profile(self):
        """
        Opens the profile and logout dialog box
        """
        profile_window = ProfileLogout(
            self.user_id,
            self.username,
            self
        )

        profile_window.logout_button.clicked.connect(
            profile_window.accept
        )

        result = profile_window.exec()

        if result == QDialog.Accepted:
            self.logout()

    # ---------------- Navigation ----------------

    def return_to_items(self):
        """
        Return to items window (items.py)
        """
        self.item_manager.show()
        self.close()

    def logout(self):
        """
        Return to the login window (main.py)
        """
        from windows.login import LogInWindow

        self.login_window = LogInWindow()

        self.login_window.show()

        self.item_manager.close()
        self.close()