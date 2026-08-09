# Author: Matthew Willingham
# Date: 07/27/2026
# Description: Spells page for D&D Character Manager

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
)

from windows.profile_logout import ProfileLogout
from data.database import get_spells


class SpellsWindow(QWidget):
    def __init__(self, user_id, username):
        super().__init__()

        self.user_id = user_id
        self.username = username

        self.spells = get_spells()

        self.setWindowTitle(
            "D&D Character Manager - Spells"
        )
        self.setFixedSize(900, 600)

        self.build_ui()
        self.load_spells()

    def build_ui(self):
        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(40, 20, 40, 25)
        main_layout.setSpacing(10)

        # ------------- Header -------------

        header_layout = QHBoxLayout()

        self.back_button = QPushButton("←")
        self.back_button.setFixedSize(60, 50)
        self.back_button.clicked.connect(
            self.return_to_dashboard
        )

        title = QLabel("Spell Manager")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            font-size: 32px;
            font-weight: bold;
        """)

        self.profile_button = QPushButton("Profile\nIcon")
        self.profile_button.setFixedSize(65, 65)
        self.profile_button.clicked.connect(
            self.open_profile
        )

        header_layout.addWidget(self.back_button)
        header_layout.addStretch()
        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.profile_button)

        main_layout.addLayout(header_layout)
        main_layout.addSpacing(20)

        # ------------- Saved Spells -------------

        saved_label = QLabel("Saved spells:")

        saved_label.setStyleSheet("""
            font-size: 18px;
        """)

        main_layout.addWidget(saved_label)

        # ------------- Table -------------

        self.spell_table = QTableWidget()

        self.spell_table.setColumnCount(5)

        self.spell_table.setHorizontalHeaderLabels([
            "Name",
            "Level",
            "School",
            "Casting Time",
            "Range",
        ])

        self.spell_table.setRowCount(0)

        self.spell_table.setFixedHeight(200)

        self.spell_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.spell_table.verticalHeader().setVisible(False)

        self.spell_table.setSelectionBehavior(
            QAbstractItemView.SelectRows
        )

        self.spell_table.setSelectionMode(
            QAbstractItemView.SingleSelection
        )

        self.spell_table.setEditTriggers(
            QAbstractItemView.NoEditTriggers
        )

        self.spell_table.cellDoubleClicked.connect(
            self.open_selected_spell
        )

        main_layout.addWidget(self.spell_table)

        main_layout.addStretch()

        # ------------- Divider -------------

        divider = QLabel()
        divider.setFixedHeight(2)

        divider.setStyleSheet("""
            background-color: #888888;
        """)

        main_layout.addWidget(divider)
        main_layout.addSpacing(10)

        # ------------- Create Spell -------------

        create_layout = QHBoxLayout()

        create_message = QLabel(
            "Select this button to create a spell!  ------→"
        )

        create_message.setStyleSheet("""
            font-size: 17px;
        """)

        self.create_button = QPushButton("+")
        self.create_button.setFixedSize(70, 70)
        self.create_button.clicked.connect(
            self.open_spell_creator
        )

        create_layout.addStretch()
        create_layout.addWidget(create_message)
        create_layout.addSpacing(20)
        create_layout.addWidget(self.create_button)
        create_layout.addStretch()

        main_layout.addLayout(create_layout)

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

    # ------------- Spell Table Functions -------------

    def add_spell(self, spell):
        self.spells.append(spell)
        self.load_spells()

    def load_spells(self):
        """
        Load spells from the database and display them in the table
        """
        self.spells = get_spells()

        self.spell_table.setRowCount(0)

        for spell in self.spells:
            row = self.spell_table.rowCount()
            self.spell_table.insertRow(row)

            self.spell_table.setItem(
                row,
                0,
                QTableWidgetItem(spell["name"])
            )

            level = spell["level"]

            if level == 0:
                level_text = "Cantrip"
            else:
                level_text = str(level)

            self.spell_table.setItem(
                row,
                1,
                QTableWidgetItem(level_text)
            )

            self.spell_table.setItem(
                row,
                2,
                QTableWidgetItem(spell["school"])
            )

            self.spell_table.setItem(
                row,
                3,
                QTableWidgetItem(
                    spell["casting_time"]
                )
            )

            self.spell_table.setItem(
                row,
                4,
                QTableWidgetItem(
                    spell["range"]
                )
            )

    def open_selected_spell(self, row, column):
        if row < 0 or row >= len(self.spells):
            return

        selected_spell = self.spells[row]

        print("Selected spell:", selected_spell["name"])
        print(selected_spell)

    # ------------- Profile -------------

    def open_profile(self):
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

    # ------------- Navigation -------------

    def return_to_dashboard(self):
        from windows.dashboard import DashboardWindow

        self.dashboard_window = DashboardWindow(
            self.user_id,
            self.username
        )

        self.dashboard_window.show()
        self.close()

    def open_spell_creator(self):
        print("Open spell creator")

    def logout(self):
        from windows.login import LogInWindow

        self.login_window = LogInWindow()
        self.login_window.show()

        self.close()