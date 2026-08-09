# Author: Matthew Willingham
# Date: 07/27/2026
# Description: Profile window for logout for D&D Character Manager

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
)
from data.database import delete_user

class ProfileLogout(QDialog):
    """
    Modal window that displays the username and a logout option
    """
    def __init__(self, user_id, username, parent=None):
        """
        Initializes the profile logout window
        """
        super().__init__(parent)

        self.user_id = user_id
        self.username = username

        self.setWindowTitle("Profile")
        self.setFixedSize(700, 330)

        self.setModal(True)

        self.build_ui()

    def build_ui(self):
        """
        Creates the modal profile logout window user interface
        """
        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(40, 20, 40, 30)
        main_layout.setSpacing(20)

        # ------------- Exit -------------

        close_layout = QHBoxLayout()
        close_layout.addStretch()

        close_button = QPushButton("X")
        close_button.setFixedSize(55, 55)

        # Rejecting closes the dialog without logging the user out
        close_button.clicked.connect(self.reject)

        close_layout.addWidget(close_button)

        main_layout.addLayout(close_layout)

        # ------------- Username -------------

        username_label = QLabel(f"Username: {self.username}")
        username_label.setAlignment(Qt.AlignCenter)

        username_label.setStyleSheet("""
            font-size: 32px;
            font-weight: bold;
            color: white;
        """)

        main_layout.addWidget(username_label)

        # ------------- Logout Button -------------

        self.logout_button = QPushButton("Logout?")
        self.logout_button.setFixedSize(460, 70)

        logout_layout = QHBoxLayout()
        logout_layout.addStretch()
        logout_layout.addWidget(self.logout_button)
        logout_layout.addStretch()

        main_layout.addLayout(logout_layout)

        # ------------- Delete Account Button -------------

        self.delete_account_button = QPushButton(
            "Delete Account"
        )

        self.delete_account_button.setFixedSize(
            460,
            60
        )

        self.delete_account_button.clicked.connect(
            self.confirm_delete_account
        )

        delete_layout = QHBoxLayout()
        delete_layout.addStretch()
        delete_layout.addWidget(self.delete_account_button)
        delete_layout.addStretch()

        main_layout.addLayout(delete_layout)

        # ------------- Warning -------------

        warning_label = QLabel(
            "Logging out will require you to login again\n"
            "to access the program"
        )

        warning_label.setAlignment(Qt.AlignCenter)
        warning_label.setFixedHeight(55)

        warning_label.setStyleSheet("""
            background-color: #ef3d0c;
            border: 3px solid #b52a08;
            border-radius: 6px;
            color: white;
            font-size: 14px;
        """)

        main_layout.addWidget(warning_label)

        self.setLayout(main_layout)

        self.setStyleSheet("""
            QDialog {
                background-color: #7d7d7d;
                border: 3px solid #444444;
            }

            QPushButton {
                background-color: white;
                border: 2px solid #777777;
                border-radius: 4px;
                font-size: 28px;
            }

            QPushButton:hover {
                background-color: #eeeeee;
            }

            QPushButton:pressed {
                background-color: #cccccc;
            }
        """)

        close_button.setStyleSheet("""
            QPushButton {
                background-color: #ef3d0c;
                border: 3px solid #b52a08;
                border-radius: 27px;
                color: white;
                font-size: 22px;
            }

            QPushButton:hover {
                background-color: #ff4a17;
            }

            QPushButton:pressed {
                background-color: #c82f08;
            }
        """)

        self.delete_account_button.setStyleSheet("""
            QPushButton {
                background-color: #ef3d0c;
                border: 3px solid #b52a08;
                border-radius: 4px;
                color: white;
                font-size: 20px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #ff4a17;
            }

            QPushButton:pressed {
                background-color: #c82f08;
            }
        """)

    def confirm_delete_account(self):
        """
        Confirm and permanently delete the logged-in user's account
        """

        result = QMessageBox.warning(
            self,
            "Delete Account?",
            "Deleting your account is permanent.\n\n"
            "All characters and saved information will be deleted.\n\n"
            "Are you sure you want to continue?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if result != QMessageBox.Yes:
            return

        delete_user(self.user_id)

        QMessageBox.information(
            self,
            "Account Deleted",
            "Your account has been deleted."
        )

        self.accept()