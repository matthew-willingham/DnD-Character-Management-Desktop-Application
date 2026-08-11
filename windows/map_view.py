# Author: Matthew Willingham
# Date: 08/10/2026
# Description: Campaign map viewr window for D&D Character Manager

import requests

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
)


class MapViewWindow(QWidget):
    """
    Window used to display the campaign map from the map viewer microservice
    """

    def __init__(self, parent_window):
        super().__init__()

        self.parent_window = parent_window

        self.setWindowTitle(
            "D&D Character Manager - Campaign Map"
        )

        self.setFixedSize(900, 650)

        self.build_ui()
        self.load_map()

    def build_ui(self):
        """
        Creates the map viewer interface.
        """
        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(25, 20, 25, 25)

        main_layout.setSpacing(15)

        # ---------------- Header ----------------

        header_layout = QHBoxLayout()

        self.back_button = QPushButton("←")

        self.back_button.setFixedSize(60, 50)

        self.back_button.clicked.connect(self.return_to_previous)

        title = QLabel("Campaign Map")

        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
        """)

        header_layout.addWidget(
            self.back_button
        )

        header_layout.addStretch()

        header_layout.addWidget(title)

        header_layout.addStretch()

        spacer = QWidget()

        spacer.setFixedSize(60, 50)

        header_layout.addWidget(spacer)

        main_layout.addLayout(header_layout)

        # ---------------- Map ----------------

        self.map_label = QLabel("Loading campaign map...")

        self.map_label.setAlignment(Qt.AlignCenter)

        self.map_label.setMinimumSize(800, 500)

        self.map_label.setStyleSheet("""
            background-color: white;
            border: 2px solid #888888;
        """)

        main_layout.addWidget(self.map_label)

        self.setLayout(main_layout)

        # ---------------- Styling ----------------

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
        """)

    def load_map(self):
        """
        Retrieves the campaign map information from the map viewer microservice and displays the image.
        """
        try:
            response = requests.get(
                "http://localhost:5559/map",
                timeout=2
            )

            response.raise_for_status()

            data = response.json()

            map_data = data.get(
                "map"
            )

            if not map_data:
                QMessageBox.warning(
                    self,
                    "Map Not Found",
                    "The campaign map information "
                    "could not be found."
                )
                return

            image_path = map_data.get(
                "image"
            )

            if not image_path:
                QMessageBox.warning(
                    self,
                    "Map Not Found",
                    "The campaign map does not "
                    "have an image."
                )
                return

            image_name = image_path.split("/")[-1]

            image_url = (
                f"http://localhost:5559/maps/"
                f"{image_name}"
            )

            image_response = requests.get(
                image_url,
                timeout=2
            )

            image_response.raise_for_status()

            pixmap = QPixmap()

            loaded = pixmap.loadFromData(
                image_response.content
            )

            if not loaded:
                QMessageBox.warning(
                    self,
                    "Image Error",
                    "The campaign map image "
                    "could not be loaded."
                )
                return

            scaled_pixmap = pixmap.scaled(
                self.map_label.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )

            self.map_label.setPixmap(
                scaled_pixmap
            )

        except requests.RequestException:
            QMessageBox.warning(
                self,
                "Map Service Unavailable",
                "The map viewer microservice "
                "could not be reached."
            )

    def return_to_previous(self):
        """
        Returns to the previous window.
        """
        self.parent_window.show()
        self.close()