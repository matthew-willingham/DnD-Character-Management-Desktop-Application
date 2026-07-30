# Author: Matthew Willingham
# Date: 07/27/2026
# Description: Login page for D&D Character Manager

from windows.dashboard import DashboardWindow
from data.database import (
    authenticate_user,
    create_user,
)
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
)

class LogInWindow(QWidget):
    """
    Window used for login, account creation, and user authentication
    """
    def __init__(self):
        """
        Initializes the login window
        """
        super().__init__()

        self.setWindowTitle("D&D Desktop Application")
        self.setFixedSize(900, 600)

        self.build_ui()

    def build_ui(self):
        """
        Creates the login window user interface
        """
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
        # Hides the password characters as the user types
        self.password_box.setEchoMode(QLineEdit.Password)
        self.password_box.setFixedWidth(400)

        password_layout.addStretch()
        password_layout.addWidget(password_label)
        password_layout.addWidget(self.password_box)
        password_layout.addStretch()

        main_layout.addLayout(user_layout)
        main_layout.addSpacing(15)
        main_layout.addLayout(password_layout)

        # ------------- Login/Create Account Buttons -------------

        self.login_button = QPushButton("Login")
        self.login_button.setFixedWidth(150)
        self.login_button.clicked.connect(self.handle_login)

        self.create_account_button = QPushButton("Create Account")
        self.create_account_button.setFixedWidth(150)
        self.create_account_button.clicked.connect(self.handle_create_account)

        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(self.login_button)
        button_layout.addStretch()
        button_layout.addWidget(self.create_account_button)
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
        """
        Validates the login form and authenticates the user
        """
        username = self.username_box.text().strip()
        password = self.password_box.text()

        # Both fields are required before it trys to authenticate
        if username == "" or password == "":
            QMessageBox.warning(
                self,
                "Missing Information",
                "Please enter a username and password."
            )
            return

        user = authenticate_user(
            username,
            password
        )

        if user is None:
            QMessageBox.warning(
                self,
                "Login Failed",
                "The username or password is incorrect."
            )

            # Clears the password so the user only needs to type the password again
            self.password_box.clear()
            self.password_box.setFocus()
            return

        # Passes the authenticated user's information to the dashboard
        self.dashboard_window = DashboardWindow(
            user["user_id"],
            user["username"]
        )

        self.dashboard_window.show()
        self.close()

    def handle_create_account(self):
        """
        Validates the form and attempts to create a new user account
        """
        username = self.username_box.text().strip()
        password = self.password_box.text()

        if username == "" or password == "":
            QMessageBox.warning(
                self,
                "Missing Information:",
                "Enter a username and password before "
                "creating an account."
            )

        account_created, message = create_user(
            username,
            password
        )

        if not account_created:
            QMessageBox.warning(
                self,
                "Account Not Created",
                message
            )

            return

        QMessageBox.information(
            self,
            "Account Created",
            message + "\n\nYou can now log in."
        )

        self.password_box.clear()
        self.password_box.setFocus()