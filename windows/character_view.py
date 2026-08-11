# Author: Matthew Willingham
# Date: 07/29/2026
# Description: Character viewer page for D&D Character Manager

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QTabWidget,
    QTextEdit,
    QListWidget,
    QGroupBox,
    QMessageBox,
    QDialog,
    QListWidgetItem,
    QCheckBox,
)

from windows.profile_logout import ProfileLogout
from data.database import set_item_equipped


class CharacterViewWindow(QWidget):
    """
    Window used to display information for a single character
    """
    def __init__(
        self,
        username,
        character,
        character_manager
    ):
        super().__init__()

        self.username = username
        self.character = character
        self.character_manager = character_manager

        self.setWindowTitle(
            "D&D Character Manager - Character Viewer"
        )
        self.setFixedSize(900, 600)

        self.build_ui()

    def build_ui(self):
        """
        Creates the main layout and widgets
        """
        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(35, 20, 35, 25)
        main_layout.setSpacing(12)

        # ---------------- Header ----------------

        header_layout = QHBoxLayout()

        self.back_button = QPushButton("←")
        self.back_button.setFixedSize(60, 50)
        self.back_button.clicked.connect(
            self.return_to_characters
        )

        character_name = self.character.get(
            "name",
            "Unnamed Character"
        )

        character_level = self.character.get(
            "level",
            1
        )

        character_class = self.character.get(
            "class",
            "Unknown Class"
        )

        character_subclass = self.character.get(
            "subclass",
            ""
        )

        if character_subclass:
            title_text = (
                f"{character_name} - Level {character_level} "
                f"{character_class}/{character_subclass}"
            )
        else:
            title_text = (
                f"{character_name} - Level {character_level} "
                f"{character_class}"
            )

        self.title = QLabel(title_text)
        self.title.setAlignment(Qt.AlignCenter)
        self.title.setWordWrap(True)

        self.title.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            background-color: white;
            border: 2px solid #777777;
            padding: 10px;
        """)

        self.edit_button = QPushButton("Edit")
        self.edit_button.setFixedSize(100, 50)
        self.edit_button.clicked.connect(
            self.edit_character
        )

        self.map_button = QPushButton("Map")
        self.map_button.setFixedSize(100, 50)
        self.map_button.clicked.connect(
            self.open_map
        )

        self.profile_button = QPushButton("Profile\nIcon")
        self.profile_button.setFixedSize(65, 65)
        self.profile_button.clicked.connect(
            self.open_profile
        )

        header_layout.addWidget(self.back_button)
        header_layout.addWidget(self.title, 1)
        header_layout.addWidget(self.edit_button)
        header_layout.addWidget(self.map_button)
        header_layout.addWidget(self.profile_button)

        main_layout.addLayout(header_layout)

        # ---------------- Tabs ----------------

        self.tabs = QTabWidget()

        self.abilities_tab = QWidget()
        self.actions_tab = QWidget()
        self.inventory_tab = QWidget()
        self.notes_tab = QWidget()

        self.tabs.addTab(
            self.abilities_tab,
            "Abilities / Saving Throws"
        )

        self.tabs.addTab(
            self.actions_tab,
            "Actions / Spells"
        )

        self.tabs.addTab(
            self.inventory_tab,
            "Inventory"
        )

        self.tabs.addTab(
            self.notes_tab,
            "Notes / Journal"
        )

        self.build_abilities_tab()
        self.build_actions_tab()
        self.build_inventory_tab()
        self.build_notes_tab()

        main_layout.addWidget(self.tabs)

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

            QTabWidget::pane {
                background-color: white;
                border: 2px solid #888888;
            }

            QTabBar::tab {
                background-color: #eeeeee;
                border: 1px solid #888888;
                padding: 10px 24px;
            }

            QTabBar::tab:selected {
                background-color: white;
                font-weight: bold;
            }

            QGroupBox {
                background-color: white;
                border: 2px solid #999999;
                margin-top: 12px;
                padding: 12px;
                font-weight: bold;
            }

            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }

            QWidget#abilityPanel {
                background-color: #eeeeee;
                border: 1px solid #bbbbbb;
            }

            QListWidget,
            QTextEdit {
                background-color: white;
                border: 1px solid #888888;
                padding: 8px;
            }
        """)

        self.edit_button.setStyleSheet("""
            QPushButton {
                background-color: #75d875;
                border: 2px solid #449944;
                border-radius: 8px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #8be68b;
            }

            QPushButton:pressed {
                background-color: #5fc45f;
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

    # ---------------- Abilities Tab ----------------

    def build_abilities_tab(self):
        """
        Creates the abilities tab for the character
        """
        layout = QVBoxLayout()
        layout.setContentsMargins(35, 25, 35, 25)
        layout.setSpacing(20)

        # ---------------- Ability Scores ----------------

        ability_group = QGroupBox("Ability Scores")

        ability_layout = QHBoxLayout()
        ability_layout.setSpacing(10)

        ability_names = [
            ("Strength", "strength"),
            ("Dexterity", "dexterity"),
            ("Constitution", "constitution"),
            ("Intelligence", "intelligence"),
            ("Wisdom", "wisdom"),
            ("Charisma", "charisma"),
        ]

        for display_name, dictionary_key in ability_names:
            score = self.character.get(
                dictionary_key,
                10
            )

            # Calculates the D&D ability modifier for the associated ability
            modifier = self.calculate_modifier(score)

            ability_panel = QWidget()
            ability_panel.setObjectName("abilityPanel")
            ability_panel.setMinimumWidth(110)

            panel_layout = QVBoxLayout()
            panel_layout.setContentsMargins(8, 8, 8, 8)
            panel_layout.setSpacing(7)

            name_label = QLabel(display_name)
            name_label.setAlignment(Qt.AlignCenter)
            name_label.setWordWrap(True)

            score_label = QLabel(str(score))
            score_label.setAlignment(Qt.AlignCenter)
            score_label.setFixedHeight(60)

            score_label.setStyleSheet("""
                background-color: white;
                border: 2px solid #888888;
                font-size: 22px;
                font-weight: bold;
            """)

            modifier_label = QLabel(
                f"Modifier: {modifier:+d}"
            )

            modifier_label.setAlignment(
                Qt.AlignCenter
            )

            panel_layout.addWidget(name_label)
            panel_layout.addWidget(score_label)
            panel_layout.addWidget(modifier_label)

            ability_panel.setLayout(panel_layout)

            ability_layout.addWidget(
                ability_panel
            )

        ability_group.setLayout(
            ability_layout
        )

        # ---------------- Character Details ----------------

        details_group = QGroupBox(
            "Character Details"
        )

        details_form = QFormLayout()
        details_form.setSpacing(10)

        details_form.addRow(
            "Race:",
            QLabel(
                self.character.get(
                    "race",
                    "Unknown"
                )
            )
        )

        details_form.addRow(
            "Subrace:",
            QLabel(
                self.character.get(
                    "subrace",
                    "None"
                )
            )
        )

        details_form.addRow(
            "Class:",
            QLabel(
                self.character.get(
                    "class",
                    "Unknown"
                )
            )
        )

        details_form.addRow(
            "Subclass:",
            QLabel(
                self.character.get(
                    "subclass",
                    "None"
                )
            )
        )

        details_form.addRow(
            "Level:",
            QLabel(
                str(
                    self.character.get(
                        "level",
                        1
                    )
                )
            )
        )

        details_group.setLayout(
            details_form
        )

        layout.addWidget(ability_group)
        layout.addWidget(details_group)
        layout.addStretch()

        self.abilities_tab.setLayout(layout)

    def calculate_modifier(self, score):
        """
        Calculates the ability modifier value
        """
        return (score - 10) // 2

    # ---------------- Actions Tab ----------------

    def build_actions_tab(self):
        """
        Creates the Actions and Spells tab
        """
        layout = QVBoxLayout()
        layout.setContentsMargins(35, 25, 35, 25)

        actions_group = QGroupBox("Actions")
        actions_layout = QVBoxLayout()

        self.actions_list = QListWidget()

        self.actions_list.addItem(
            "Melee Attack — Attack with an equipped weapon"
        )

        self.actions_list.addItem(
            "Ranged Attack — Attack with a ranged weapon"
        )

        self.actions_list.addItem(
            "Dash — Gain additional movement"
        )

        self.actions_list.addItem(
            "Dodge — Focus on avoiding attacks"
        )

        actions_layout.addWidget(
            self.actions_list
        )

        actions_group.setLayout(
            actions_layout
        )

        spells_group = QGroupBox("Known Spells")
        spells_layout = QVBoxLayout()

        self.spells_list = QListWidget()

        spells = self.character.get(
            "spells",
            []
        )

        if spells:
            for spell in spells:
                self.spells_list.addItem(
                    str(spell)
                )
        else:
            self.spells_list.addItem(
                "No spells have been added."
            )

        spells_layout.addWidget(
            self.spells_list
        )

        spells_group.setLayout(
            spells_layout
        )

        layout.addWidget(actions_group)
        layout.addWidget(spells_group)

        self.actions_tab.setLayout(layout)

    # ---------------- Inventory Tab ----------------

    def build_inventory_tab(self):
        """
        Creates the Inventory tab and allows weapons to be equipped/unequipped
        """
        layout = QVBoxLayout()
        layout.setContentsMargins(35, 25, 35, 25)

        inventory_group = QGroupBox(
            "Character Inventory"
        )

        inventory_layout = QVBoxLayout()

        self.inventory_list = QListWidget()

        inventory = self.character.get(
            "inventory",
            []
        )

        if inventory:
            for item in inventory:

                if item["category"] == "Weapon":
                    list_item = QListWidgetItem()

                    item_widget = QWidget()
                    item_layout = QHBoxLayout()

                    item_layout.setContentsMargins(
                        5,
                        2,
                        5,
                        2
                    )

                    item_label = QLabel(
                        f'{item["name"]} '
                        f'x{item["quantity"]} - '
                        f'{item.get("damage_dice", "")} '
                        f'{item.get("damage_type", "")}'
                    )

                    equipped_box = QCheckBox(
                        "Equipped"
                    )

                    equipped_box.setChecked(
                        item.get("equipped", False)
                    )

                    equipped_box.stateChanged.connect(
                        lambda state,
                        item_id=item["id"]:
                            self.change_equipped_weapon(
                                item_id,
                                state
                            )
                    )

                    item_layout.addWidget(
                        item_label
                    )

                    item_layout.addStretch()

                    attack_button = QPushButton(
                        "Attack"
                    )

                    attack_button.clicked.connect(
                        lambda checked=False,
                        weapon=item:
                            self.open_weapon_attack(
                                weapon
                            )
                    )

                    item_layout.addWidget(
                        equipped_box
                    )

                    item_layout.addWidget(
                        attack_button
                    )

                    item_widget.setLayout(
                        item_layout
                    )

                    list_item.setSizeHint(
                        item_widget.sizeHint()
                    )

                    self.inventory_list.addItem(
                        list_item
                    )

                    self.inventory_list.setItemWidget(
                        list_item,
                        item_widget
                    )

                else:
                    item_text = (
                        f'{item["name"]} '
                        f'x{item["quantity"]}'
                    )

                    self.inventory_list.addItem(
                        item_text
                    )

        else:
            self.inventory_list.addItem(
                "No items have been added."
            )

        inventory_layout.addWidget(
            self.inventory_list
        )

        inventory_group.setLayout(
            inventory_layout
        )

        layout.addWidget(
            inventory_group
        )

        self.inventory_tab.setLayout(
            layout
        )

    def change_equipped_weapon(self, item_id, state):
        """
        Equips/unequips a weapon
        """
        equipped = (
            state == Qt.Checked.value
        )

        set_item_equipped(
            self.character["id"],
            item_id,
            equipped
        )

        for item in self.character["inventory"]:
            if item["id"] == item_id:
                item["equipped"] = equipped
                break

    def open_weapon_attack(self, weapon):
        """
        Opens the attack probability window for a weapon
        """
        from windows.attack_view import AttackViewWindow

        self.attack_window = AttackViewWindow(
            self.character,
            weapon,
            self
        )

        self.attack_window.show()
        self.hide()

    # ---------------- Notes Tab ----------------

    def build_notes_tab(self):
        """
        Creates the Notes tab
        """
        layout = QVBoxLayout()
        layout.setContentsMargins(35, 25, 35, 25)

        instructions = QLabel(
            "Enter notes about your character, campaign, "
            "quests, or important events:"
        )

        instructions.setWordWrap(True)

        self.notes_box = QTextEdit()

        self.notes_box.setPlaceholderText(
            "Enter character notes here..."
        )

        self.notes_box.setPlainText(
            self.character.get(
                "notes",
                ""
            )
        )

        self.save_notes_button = QPushButton(
            "Save Notes"
        )

        self.save_notes_button.setFixedSize(
            130,
            45
        )

        self.save_notes_button.clicked.connect(
            self.save_notes
        )

        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(
            self.save_notes_button
        )

        layout.addWidget(instructions)
        layout.addWidget(self.notes_box)
        layout.addLayout(button_layout)

        self.notes_tab.setLayout(layout)

    def save_notes(self):
        """
        Saves the character's notes
        """
        self.character["notes"] = (
            self.notes_box.toPlainText()
        )

        QMessageBox.information(
            self,
            "Notes Saved",
            "The character notes were saved for "
            "this session."
        )

    # ---------------- Character Editing ----------------

    def edit_character(self):
        """
        Current placeholder, will direct to character editing screen later
        """
        QMessageBox.information(
            self,
            "Edit Character",
            "Character editing will be added later."
        )

    # ---------------- Map Viewing ----------------

    def open_map(self):
        """
        Opens the campaign map viewer.
        """
        from windows.map_view import MapViewWindow

        self.map_window = MapViewWindow(
            self
        )

        self.map_window.show()
        self.hide()

    # ---------------- Profile ----------------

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

    # ---------------- Navigation ----------------

    def return_to_characters(self):
        """
        Returns to the Characters window (characters.py)
        """
        self.character_manager.show()
        self.close()

    def logout(self):
        """
        Returns to the login screen, logging the user out        
        """
        from windows.login import LogInWindow

        self.login_window = LogInWindow()
        self.login_window.show()

        self.character_manager.close()
        self.close()