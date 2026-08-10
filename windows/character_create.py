# Author: Matthew Willingham
# Date: 07/27/2026
# Description: Character creation page for D&D Character Manager

from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QComboBox,
    QSpinBox,
    QAbstractSpinBox,
    QTabWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QMessageBox,
    QDialog,
)

from data.character_data import RACES, CLASSES
from windows.profile_logout import ProfileLogout
import requests


class CharacterCreateWindow(QWidget):
    """
    Window used to collect and validate information for a new character
    """
    def __init__(self, username, character_manager):
        super().__init__()

        self.username = username
        self.character_manager = character_manager

        self.setWindowTitle(
            "D&D Character Manager - Character Creator"
        )
        self.setFixedSize(900, 600)

        self.build_ui()

    def build_ui(self):
        """
        Creates the main layout and widgets
        """
        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(40, 20, 40, 25)
        main_layout.setSpacing(15)

        # ---------------- Header ----------------

        header_layout = QHBoxLayout()

        self.back_button = QPushButton("←")
        self.back_button.setFixedSize(60, 50)
        self.back_button.clicked.connect(
            self.return_to_characters
        )

        title = QLabel("Character Creator")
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

        # ---------------- Character Name ----------------

        name_layout = QHBoxLayout()

        name_label = QLabel("Character Name:")

        self.name_box = QLineEdit()
        self.name_box.setPlaceholderText(
            "Enter your character's name"
        )
        self.name_box.setMaximumWidth(450)

        name_layout.addStretch()
        name_layout.addWidget(name_label)
        name_layout.addWidget(self.name_box)
        name_layout.addStretch()

        main_layout.addLayout(name_layout)

        # ---------------- Tabs ----------------

        self.tabs = QTabWidget()

        self.race_tab = QWidget()
        self.class_tab = QWidget()
        self.skills_tab = QWidget()

        self.tabs.addTab(self.race_tab, "Race")
        self.tabs.addTab(self.class_tab, "Class")
        self.tabs.addTab(self.skills_tab, "Skills / Spells")

        self.build_race_tab()
        self.build_class_tab()
        self.build_skills_tab()

        main_layout.addWidget(self.tabs)

        # ---------------- Finish Button ----------------

        finish_layout = QHBoxLayout()
        finish_layout.addStretch()

        self.finish_button = QPushButton("Finish")
        self.finish_button.setFixedSize(110, 55)
        self.finish_button.clicked.connect(
            self.finish_character
        )

        finish_layout.addWidget(self.finish_button)

        main_layout.addLayout(finish_layout)

        self.setLayout(main_layout)

        self.apply_styles()

    # ---------------- Race Tab ----------------

    def build_race_tab(self):
        """
        Creates the race and subrace creation selection area
        """
        layout = QVBoxLayout()
        layout.setContentsMargins(100, 55, 100, 55)

        form = QFormLayout()
        form.setSpacing(25)

        self.race_box = QComboBox()
        self.race_box.addItem("Select a race")
        self.race_box.addItems(RACES.keys())

        self.subrace_box = QComboBox()
        self.subrace_box.addItem("Select a race first")

        # Updates the subraces list when the user selects a new race
        self.race_box.currentTextChanged.connect(
            self.update_subraces
        )

        form.addRow("Race:", self.race_box)
        form.addRow("Subrace:", self.subrace_box)

        description = QLabel(
            "Choose the race and subrace that defines your character."
        )

        description.setAlignment(Qt.AlignCenter)
        description.setWordWrap(True)

        layout.addLayout(form)
        layout.addSpacing(35)
        layout.addWidget(description)
        layout.addStretch()

        self.race_tab.setLayout(layout)

    def update_subraces(self, race):
        """
        Updates the subrace options for the selected race
        """
        self.subrace_box.clear()

        race_subraces = RACES.get(race)

        if race_subraces is None:
            self.subrace_box.addItem(
                "Select a race first"
            )
            return

        self.subrace_box.addItems(race_subraces)

    # ---------------- Class Tab ----------------

    def build_class_tab(self):
        """
        Creates the class, subclass, and level creation selection area
        """
        layout = QVBoxLayout()
        layout.setContentsMargins(100, 45, 100, 45)

        form = QFormLayout()
        form.setSpacing(20)

        self.class_box = QComboBox()
        self.class_box.addItem("Select a class")
        self.class_box.addItems(CLASSES.keys())

        self.subclass_box = QComboBox()
        self.subclass_box.addItem(
            "Select a class first"
        )

        # Updates the subclass list when the user selects a new class
        self.class_box.currentTextChanged.connect(
            self.update_subclasses
        )

        self.level_box = QSpinBox()
        self.level_box.setRange(1, 20)
        self.level_box.setValue(1)
        self.level_box.setButtonSymbols(
            QAbstractSpinBox.UpDownArrows
        )

        form.addRow("Class:", self.class_box)
        form.addRow("Subclass:", self.subclass_box)
        form.addRow("Level:", self.level_box)

        description = QLabel(
            "Choose your character's class, subclass, "
            "and current level."
        )

        description.setAlignment(Qt.AlignCenter)
        description.setWordWrap(True)

        layout.addLayout(form)
        layout.addSpacing(30)
        layout.addWidget(description)
        layout.addStretch()

        self.class_tab.setLayout(layout)

    def update_subclasses(self, character_class):
        """
        Updates the subclass options for the selected class
        """
        self.subclass_box.clear()

        class_subclasses = CLASSES.get(
            character_class
        )

        if class_subclasses is None:
            self.subclass_box.addItem(
                "Select a class first"
            )
            return

        self.subclass_box.addItems(
            class_subclasses
        )

    # ---------------- Skills/Spells Tab ----------------

    def build_skills_tab(self):
        """
        Creates the ability score creation selection area
        """
        layout = QVBoxLayout()
        layout.setContentsMargins(100, 30, 100, 30)

        instructions = QLabel(
            "Enter your character's ability scores."
        )

        instructions.setAlignment(Qt.AlignCenter)

        form = QFormLayout()
        form.setSpacing(10)

        # Ability scores use the same range and starting value
        self.strength_box = self.create_ability_box()
        self.dexterity_box = self.create_ability_box()
        self.constitution_box = self.create_ability_box()
        self.intelligence_box = self.create_ability_box()
        self.wisdom_box = self.create_ability_box()
        self.charisma_box = self.create_ability_box()

        # Create one randomizer button for each ability
        self.strength_random_button = (
            self.create_randomizer_button(
                self.strength_box
            )
        )

        self.dexterity_random_button = (
            self.create_randomizer_button(
                self.dexterity_box
            )
        )

        self.constitution_random_button = (
            self.create_randomizer_button(
                self.constitution_box
            )
        )

        self.intelligence_random_button = (
            self.create_randomizer_button(
                self.intelligence_box
            )
        )

        self.wisdom_random_button = (
            self.create_randomizer_button(
                self.wisdom_box
            )
        )

        self.charisma_random_button = (
            self.create_randomizer_button(
                self.charisma_box
            )
        )

        # Place each ability box beside its randomizer button
        strength_layout = self.create_ability_layout(
            self.strength_box,
            self.strength_random_button
        )

        dexterity_layout = self.create_ability_layout(
            self.dexterity_box,
            self.dexterity_random_button
        )

        constitution_layout = self.create_ability_layout(
            self.constitution_box,
            self.constitution_random_button
        )

        intelligence_layout = self.create_ability_layout(
            self.intelligence_box,
            self.intelligence_random_button
        )

        wisdom_layout = self.create_ability_layout(
            self.wisdom_box,
            self.wisdom_random_button
        )

        charisma_layout = self.create_ability_layout(
            self.charisma_box,
            self.charisma_random_button
        )

        # Add each ability row to the form
        form.addRow(
            "Strength:",
            strength_layout
        )

        form.addRow(
            "Dexterity:",
            dexterity_layout
        )

        form.addRow(
            "Constitution:",
            constitution_layout
        )

        form.addRow(
            "Intelligence:",
            intelligence_layout
        )

        form.addRow(
            "Wisdom:",
            wisdom_layout
        )

        form.addRow(
            "Charisma:",
            charisma_layout
        )

        layout.addWidget(instructions)
        layout.addSpacing(15)
        layout.addLayout(form)
        layout.addStretch()

        self.skills_tab.setLayout(layout)

    def create_ability_box(self):
        """
        Creates the ability score input section
        """
        ability_box = QSpinBox()

        ability_box.setRange(1, 30)
        ability_box.setValue(10)

        ability_box.setButtonSymbols(
            QAbstractSpinBox.UpDownArrows
        )

        return ability_box

    def create_ability_layout(self, ability_box, randomizer_button):
        """
        Create the layout for the ability score and randomizer buttons
        """
        layout = QHBoxLayout()

        layout.addWidget(ability_box)
        layout.addWidget(randomizer_button)

        return layout
    
    # ---------------- Complete ----------------

    def finish_character(self):
        """
        Validates, reviews, and submits the completed character
        """
        character_name = self.name_box.text().strip()

        race = self.race_box.currentText()
        subrace = self.subrace_box.currentText()

        character_class = self.class_box.currentText()
        subclass = self.subclass_box.currentText()

        level = self.level_box.value()

        # A character name is required to save the character
        if character_name == "":
            QMessageBox.warning(
                self,
                "Missing Character Name",
                "Please enter a name for your character."
            )

            self.name_box.setFocus()
            return

        # A race is required to save the character
        if race == "Select a race":
            QMessageBox.warning(
                self,
                "Missing Race",
                "Please select a race."
            )

            self.tabs.setCurrentWidget(
                self.race_tab
            )
            return

        # A class is required to save the character
        if character_class == "Select a class":
            QMessageBox.warning(
                self,
                "Missing Class",
                "Please select a class."
            )

            self.tabs.setCurrentWidget(
                self.class_tab
            )
            return

        strength = self.strength_box.value()
        dexterity = self.dexterity_box.value()
        constitution = self.constitution_box.value()
        intelligence = self.intelligence_box.value()
        wisdom = self.wisdom_box.value()
        charisma = self.charisma_box.value()

        # Builds the summary dialog information before confirming
        summary = (
            f"Name: {character_name}\n"
            f"Race: {race}\n"
            f"Subrace: {subrace}\n"
            f"Class: {character_class}\n"
            f"Subclass: {subclass}\n"
            f"Level: {level}\n\n"
            f"Strength: {strength}\n"
            f"Dexterity: {dexterity}\n"
            f"Constitution: {constitution}\n"
            f"Intelligence: {intelligence}\n"
            f"Wisdom: {wisdom}\n"
            f"Charisma: {charisma}"
        )

        result = QMessageBox.question(
            self,
            "Create Character?",
            "Please review your character:\n\n"
            f"{summary}\n\n"
            "Would you like to create this character?",
            QMessageBox.Yes | QMessageBox.No,
        )

        if result == QMessageBox.Yes:
            print("Character created:")
            print(summary)

            QMessageBox.information(
                self,
                "Character Created",
                f"{character_name} was created successfully!"
            )

            new_character = {
                "name": character_name,
                "level": level,
                "race": race,
                "subrace": subrace,
                "class": character_class,
                "subclass": subclass,
                "strength": strength,
                "dexterity": dexterity,
                "constitution": constitution,
                "intelligence": intelligence,
                "wisdom": wisdom,
                "charisma": charisma,
                "spells": [],
                "inventory": [],
                "notes": "",
            }

            self.character_manager.add_character(new_character)
            self.character_manager.show()
            self.close()

    # ---------------- Ability Scores ----------------

    def roll_ability_score(self, ability_box):
        """
        Rolls one ability score using the randomizer microservice
        """

        try:
            response = requests.post(
                "http://localhost:5552/random/numbers",
                json={
                    "count": 4,
                    "minimum": 1,
                    "maximum": 6
                },
                timeout=2
            )

            response.raise_for_status()

            rolls = response.json()["numbers"]

            # Sorts the rolls from highest to lowest
            rolls.sort(reverse=True)

            # Adds the three highest rolls together
            score = sum(rolls[:3])

            ability_box.setValue(score)

        except requests.RequestException:
            QMessageBox.warning(
                self,
                "Randomizer Unavailable",
                "The randomizer microservice could not be reached."
            )

    def create_randomizer_button(self, ability_box):
        """
        Creates the randomizer buttons
        """

        button = QPushButton()

        button.setFixedSize(40, 40)

        button.setIcon(
            QIcon("images/randomizericond6.png")
        )

        button.setIconSize(
            QSize(28, 28)
        )

        button.setToolTip(
            "Roll 4d6 and drop the lowest roll"
        )

        button.clicked.connect(
            lambda: self.roll_ability_score(
                ability_box
            )
        )

        return button

    # ---------------- Navigation ----------------

    def return_to_characters(self):
        """
        Returns to the existing character manager (and does not save)
        """
        self.character_manager.show()
        self.close()

    def open_profile(self):
        """
        Opens the profile and logout dialog box
        """
        profile_window = ProfileLogout(
            self.character_manager.user_id,
            self.username,
            self
        )

        profile_window.logout_button.clicked.connect(
            profile_window.accept
        )

        result = profile_window.exec()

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

    # ---------------- Styling ----------------

    def apply_styles(self):
        """
        Applys the styles for this window
        """
        
        self.setStyleSheet("""
            QWidget {
                background-color: #d9d9d9;
                font-size: 17px;
            }

            QLineEdit,
            QComboBox {
                background-color: white;
                border: 1px solid #777777;
                padding: 6px;
                min-height: 26px;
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

            QTabWidget::pane {
                background-color: white;
                border: 2px solid #888888;
            }

            QTabBar::tab {
                background-color: #eeeeee;
                border: 1px solid #888888;
                padding: 10px 35px;
            }

            QTabBar::tab:selected {
                background-color: white;
                font-weight: bold;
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

        self.finish_button.setStyleSheet("""
            QPushButton {
                background-color: #55bb55;
                border: 2px solid #388838;
                border-radius: 27px;
                color: white;
                font-size: 16px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #67cc67;
            }

            QPushButton:pressed {
                background-color: #419941;
            }
        """)