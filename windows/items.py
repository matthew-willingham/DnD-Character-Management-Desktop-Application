# Author: Matthew Willingham
# Date: 07/27/2026
# Description: Items page for D&D Character Manager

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
    QLineEdit,
    QComboBox,
)
from PySide6.QtGui import QColor

from windows.profile_logout import ProfileLogout
from data.database import get_items
import requests


class ItemsWindow(QWidget):
    def __init__(self, user_id, username):
        super().__init__()

        self.user_id = user_id
        self.username = username
        self.items = []
        self.rarity_colors = {}

        self.setWindowTitle(
            "D&D Character Manager - Items"
        )
        self.setFixedSize(900, 600)

        self.build_ui()
        self.load_items()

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

        title = QLabel("Item Manager")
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

        # ------------- Saved Items -------------

        saved_label = QLabel("Saved items:")

        saved_label.setStyleSheet("""
            font-size: 18px;
        """)

        main_layout.addWidget(saved_label)

        # ------------- Search -------------

        self.search_box = QLineEdit()

        self.search_box.setPlaceholderText(
            "Search items..."
        )

        self.search_box.textChanged.connect(
            self.filter_items
        )

        main_layout.addWidget(self.search_box)

        # ------------- Filter -------------

        self.category_filter = QComboBox()

        self.category_filter.addItems([
            "All",
            "Weapon",
            "Armor",
            "Potion",
            "Adventuring Gear",
            "Wondrous Item",
            "Ring",
        ])

        self.rarity_filter = QComboBox()

        self.rarity_filter.addItems([
            "All",
            "Common",
            "Uncommon",
            "Rare",
            "Very Rare",
            "Legendary",
        ])

        self.category_filter.currentTextChanged.connect(
            self.filter_items
    )

        self.rarity_filter.currentTextChanged.connect(
            self.filter_items
        )

        # ------------- Table -------------

        self.item_table = QTableWidget()

        self.item_table.setColumnCount(5)

        self.item_table.setHorizontalHeaderLabels([
            "Name",
            "Type",
            "Rarity",
            "Weight",
            "Value",
        ])

        self.item_table.setRowCount(0)

        self.item_table.setFixedHeight(200)

        self.item_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.item_table.verticalHeader().setVisible(False)

        self.item_table.setSelectionBehavior(
            QAbstractItemView.SelectRows
        )

        self.item_table.setSelectionMode(
            QAbstractItemView.SingleSelection
        )

        self.item_table.setEditTriggers(
            QAbstractItemView.NoEditTriggers
        )

        self.item_table.cellDoubleClicked.connect(
            self.open_selected_item
        )

        main_layout.addWidget(self.item_table)

        main_layout.addStretch()

        # ------------- Divider -------------

        divider = QLabel()
        divider.setFixedHeight(2)

        divider.setStyleSheet("""
            background-color: #888888;
        """)

        main_layout.addWidget(divider)
        main_layout.addSpacing(10)

        # ------------- Create Item -------------

        create_layout = QHBoxLayout()

        create_message = QLabel(
            "Select this button to create an item!  ------→"
        )

        create_message.setStyleSheet("""
            font-size: 17px;
        """)

        self.create_button = QPushButton("+")
        self.create_button.setFixedSize(70, 70)
        self.create_button.clicked.connect(
            self.open_item_creator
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

    # ------------- Rarity Color Microservice -------------

    def get_rarity_color(self, rarity):
        """
        Get the display color for an item rarity from the color-selector microservice.
        """
        rarity_key = rarity.lower().replace(" ", "_")

        if rarity_key in self.rarity_colors:
            return self.rarity_colors[rarity_key]
        
        try:
            response = requests.get(
                f"http://localhost:5558/rarity/{rarity_key}",
                timeout=1
            )

            response.raise_for_status()

            color = response.json().get(
                "color",
                "gray"
            )

        except requests.RequestException:
            color = "gray"

        self.rarity_colors[rarity_key] = color

        return color

    # ------------- Item Table Functions -------------


    def open_selected_item(self, row, column):
        """
        Opens the selected item in the item viewer
        """
        if row < 0 or row >= len(self.items):
            return

        from windows.item_view import ItemViewWindow

        selected_item = self.items[row]

        self.item_view_window = ItemViewWindow(
            self.user_id,
            self.username,
            selected_item,
            self
        )

        self.item_view_window.show()
        self.hide()

    def add_item(self, item):
        self.items.append(item)
        self.load_items()

    def load_items(self):
        """
        Loads items from the database into the item table
        """
        self.items = get_items()

        self.item_table.setRowCount(0)

        for item in self.items:
            row = self.item_table.rowCount()
            self.item_table.insertRow(row)

            rarity_color = self.get_rarity_color(
                item["rarity"]
            )

            name_item = QTableWidgetItem(
                item["name"]
            )

            name_item.setForeground(
                QColor(rarity_color)
            )

            self.item_table.setItem(
                row,
                0,
                name_item
            )

            self.item_table.setItem(
                row,
                1,
                QTableWidgetItem(item["category"])
            )

            self.item_table.setItem(
                row,
                2,
                QTableWidgetItem(item["rarity"])
            )

            self.item_table.setItem(
                row,
                3,
                QTableWidgetItem(str(item["weight"]))
            )

            self.item_table.setItem(
                row,
                4,
                QTableWidgetItem(str(item["value"]))
            )

    def filter_items(self):
        """
        Filter the item table using the search box,
        category filter, and rarity filter.
        """
        search_text = (
            self.search_box.text()
            .strip()
            .lower()
        )

        selected_category = (
            self.category_filter.currentText()
        )

        selected_rarity = (
            self.rarity_filter.currentText()
        )

        for row in range(
            self.item_table.rowCount()
        ):
            name = (
                self.item_table.item(row, 0)
                .text()
                .lower()
            )

            category = (
                self.item_table.item(row, 1)
                .text()
            )

            rarity = (
                self.item_table.item(row, 2)
                .text()
            )

            search_matches = (
                search_text in name
                or search_text in category.lower()
                or search_text in rarity.lower()
            )

            category_matches = (
                selected_category == "All"
                or category == selected_category
            )

            rarity_matches = (
                selected_rarity == "All"
                or rarity == selected_rarity
            )

            visible = (
                search_matches
                and category_matches
                and rarity_matches
            )

            self.item_table.setRowHidden(
                row,
                not visible
            )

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

    def open_item_creator(self):
        print("Open item creator")

    def logout(self):
        from windows.login import LogInWindow

        self.login_window = LogInWindow()
        self.login_window.show()

        self.close()