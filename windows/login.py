# Author: Matthew Willingham
# Date: 07/27/2026
# Description: Login page for D&D Character Manager

from windows.dashboard import DashboardWindow
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
)

class LogInWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("D&D Desktop Application")
        self.setFixedSize(900, 600)

        self.build_ui()

    def build_ui(self):

        main_layout = QVBoxLayout()
        main_layout.setAlignment(Qt.AlignTop)
        main_layout.setContentsMargins(80, 40, 80, 40)

        # ------------- Title -------------
        title = QLabel("D&D Desktop Application")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
        """)

        main_layout.addWidget(title)
        main_layout.addSpacing(80)

        # ------------- Username -------------
        
        user_layout = QHBoxLayout()

        username_label = QLabel("Username:")
        username_label.setFixedWidth(140)

        self.username_box = QLineEdit()
        self.username_box.setFixedWidth(400)

        user_layout.addStretch()
        user_layout.addWidget(username_label)
        user_layout.addWidget(self.username_box)
        user_layout.addStretch()

        # ------------- Password -------------

        password_layout = QHBoxLayout()

        password_label = QLabel("Password:")
        password_label.setFixedWidth(140)

        self.password_box = QLineEdit()
        self.password_box.setEchoMode(QLineEdit.Password)
        self.password_box.setFixedWidth(400)

        password_layout.addStretch()
        password_layout.addWidget(password_label)
        password_layout.addWidget(self.password_box)
        password_layout.addStretch()

        main_layout.addLayout(user_layout)
        main_layout.addSpacing(15)
        main_layout.addLayout(password_layout)

        # ------------- Login Button -------------

        self.login_button = QPushButton("Login")
        self.login_button.setFixedWidth(150)
        self.login_button.clicked.connect(self.handle_login)

        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(self.login_button)
        button_layout.addStretch()

        main_layout.addSpacing(25)
        main_layout.addLayout(button_layout)

        main_layout.addStretch()

        # ------------- Description -------------

        description = QLabel(
            "Create and manage characters, spells,\n"
            "items, and even design and add your own\n"
            "homebrew ideas to your characters!"
        )

        description.setAlignment(Qt.AlignCenter)

        description.setStyleSheet("""
            font-size: 18px;
        """)

        main_layout.addWidget(description)

        self.setLayout(main_layout)

        self.setStyleSheet("""
            QWidget{
                background:#d9d9d9;
                font-size:18px;
            }

            QLineEdit{
                background:white;
                border:1px solid gray;
                padding:4px;
            }

            QPushButton{
                padding:8px;
            }
        """)

    def handle_login(self):
        username = self.username_box.text()
        password = self.password_box.text()

        if username == "" or password == "":
            print("Please enter a username and password to login.")
            return

        self.dashboard_window = DashboardWindow(username)
        self.dashboard_window.show()

        self.close()