# Author: Matthew Willingham
# Date: 08/10/2026
# Description: Weapon attack window for D&D Character Manager

import requests

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QSpinBox,
    QMessageBox,
)


class AttackViewWindow(QWidget):
    """
    Window used to calculate and roll attacks
    """

    def __init__(self, character, weapon, parent_window):
        super().__init__()

        self.character = character
        self.weapon = weapon
        self.parent_window = parent_window

        self.setWindowTitle(
            f'{self.weapon["name"]} Attack'
        )

        self.setFixedSize(600, 500)

        self.attack_bonus = (
            self.calculate_attack_bonus()
        )

        self.build_ui()

    def build_ui(self):
        """
        Creates the main layout and widgets
        """
        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(40, 30, 40, 30)

        main_layout.setSpacing(15)

        # ---------------- Weapon Name ----------------

        weapon_name = QLabel(
            self.weapon["name"]
        )

        weapon_name.setAlignment(
            Qt.AlignCenter
        )

        weapon_name.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
        """)

        main_layout.addWidget(
            weapon_name
        )

        # ---------------- Weapon Information ----------------

        info_form = QFormLayout()
        info_form.setSpacing(12)

        damage_text = (
            f'{self.weapon.get("damage_dice", "")} '
            f'{self.weapon.get("damage_type", "")}'
        )

        damage_label = QLabel(
            damage_text
        )

        ability_label = QLabel(
            self.weapon.get(
                "attack_ability",
                "Strength"
            )
        )

        attack_bonus_label = QLabel(
            f'{self.attack_bonus:+d}'
        )

        properties_label = QLabel(
            self.weapon.get(
                "properties",
                ""
            )
        )

        properties_label.setWordWrap(
            True
        )

        info_form.addRow(
            "Damage:",
            damage_label
        )

        info_form.addRow(
            "Attack Ability:",
            ability_label
        )

        info_form.addRow(
            "Attack Bonus:",
            attack_bonus_label
        )

        info_form.addRow(
            "Properties:",
            properties_label
        )

        main_layout.addLayout(
            info_form
        )

        # ---------------- Armor Class ----------------

        ac_layout = QHBoxLayout()

        ac_label = QLabel(
            "Target AC:"
        )

        self.ac_box = QSpinBox()

        self.ac_box.setRange(
            1,
            40
        )

        self.ac_box.setValue(
            15
        )

        ac_layout.addStretch()

        ac_layout.addWidget(
            ac_label
        )

        ac_layout.addWidget(
            self.ac_box
        )

        ac_layout.addStretch()

        main_layout.addLayout(
            ac_layout
        )

        # ---------------- Hit Probability ----------------

        self.probability_label = QLabel(
            "Chance to Hit: --"
        )

        self.probability_label.setAlignment(
            Qt.AlignCenter
        )

        self.calculate_button = QPushButton(
            "Calculate Hit Probability"
        )

        self.calculate_button.clicked.connect(
            self.calculate_hit_probability
        )

        main_layout.addWidget(
            self.probability_label
        )

        main_layout.addWidget(
            self.calculate_button
        )

        # ---------------- Attack Roll ----------------

        self.attack_result_label = QLabel(
            "Attack Roll: --"
        )

        self.attack_result_label.setAlignment(
            Qt.AlignCenter
        )

        self.attack_button = QPushButton(
            "Roll Attack"
        )

        self.attack_button.clicked.connect(
            self.roll_attack
        )

        main_layout.addWidget(
            self.attack_result_label
        )

        main_layout.addWidget(
            self.attack_button
        )

        # ---------------- Damage Probability ----------------

        self.damage_label = QLabel(
            "Damage: --"
        )

        self.damage_label.setAlignment(
            Qt.AlignCenter
        )

        self.damage_label.setWordWrap(
            True
        )

        self.damage_button = QPushButton(
            "Calculate Damage"
        )

        self.damage_button.clicked.connect(
            self.calculate_damage
        )

        main_layout.addWidget(
            self.damage_label
        )

        main_layout.addWidget(
            self.damage_button
        )

        main_layout.addStretch()

        # ---------------- Back ----------------

        back_button = QPushButton(
            "Back"
        )

        back_button.clicked.connect(
            self.return_to_character
        )

        main_layout.addWidget(
            back_button
        )

        self.setLayout(
            main_layout
        )

        # ---------------- Styling ----------------

        self.setStyleSheet("""
            QWidget {
                background-color: #d9d9d9;
                font-size: 16px;
            }

            QPushButton {
                background-color: white;
                border: 2px solid #777777;
                padding: 8px;
            }

            QPushButton:hover {
                background-color: #eeeeee;
            }

            QPushButton:pressed {
                background-color: #cccccc;
            }

            QSpinBox {
                background-color: white;
                border: 1px solid #888888;
                padding: 5px;
            }
        """)

    # ---------------- Ability / Attack Calculations ----------------

    def calculate_modifier(self, score):
        """
        Calculates the D&D ability modifier
        """
        return (score - 10) // 2

    def get_weapon_modifier(self):
        """
        Returns the ability modifier used by the weapon
        """
        attack_ability = self.weapon.get(
            "attack_ability",
            "Strength"
        )

        if attack_ability == "Dexterity":
            score = self.character.get(
                "dexterity",
                10
            )

        else:
            score = self.character.get(
                "strength",
                10
            )

        return self.calculate_modifier(
            score
        )

    def calculate_proficiency_bonus(self):
        """
        Calculates proficiency bonus based on the character's level
        """
        level = self.character.get("level", 1)

        return 2 + ((level - 1) // 4)

    def calculate_attack_bonus(self):
        """
        Calculates the total weapon attack bonus
        """
        ability_modifier = (
            self.get_weapon_modifier()
        )

        proficiency_bonus = (
            self.calculate_proficiency_bonus()
        )

        return (
            ability_modifier
            + proficiency_bonus
        )

    # ---------------- Probability Microservice ----------------

    def calculate_hit_probability(self):
        """
        Calculates the probability that the attack will hit
        """
        armor_class = self.ac_box.value()

        dice_notation = (
            f"1d20{self.attack_bonus:+d}"
        )

        try:
            response = requests.post(
                "http://localhost:8000/probability/dice",
                json={
                    "dice": dice_notation
                },
                timeout=2
            )

            response.raise_for_status()

            data = response.json()

            distribution = data[
                "distribution"
            ]

            hit_probability = 0

            for result, probability in distribution.items():
                if int(result) >= armor_class:
                    hit_probability += probability

            percentage = (
                hit_probability * 100
            )

            self.probability_label.setText(
                f"Chance to Hit: "
                f"{percentage:.1f}%"
            )

        except requests.RequestException:
            QMessageBox.warning(
                self,
                "Probability Service Unavailable",
                "The probability microservice "
                "could not be reached."
            )

    # ---------------- Randomizer Microservice ----------------

    def roll_attack(self):
        """
        Rolls an actual d20 attack using the
        randomizer microservice.
        """
        armor_class = self.ac_box.value()

        try:
            response = requests.post(
                "http://localhost:5552/random/numbers",
                json={
                    "count": 1,
                    "minimum": 1,
                    "maximum": 20
                },
                timeout=2
            )

            response.raise_for_status()

            roll = response.json()[
                "numbers"
            ][0]

            total = (
                roll
                + self.attack_bonus
            )

            if roll == 20:
                result_text = (
                    "Critical Hit!"
                )

            elif roll == 1:
                result_text = (
                    "Critical Miss!"
                )

            elif total >= armor_class:
                result_text = (
                    "Hit!"
                )

            else:
                result_text = (
                    "Miss!"
                )

            self.attack_result_label.setText(
                f"Attack Roll: "
                f"{roll} + {self.attack_bonus} "
                f"= {total} - {result_text}"
            )

        except requests.RequestException:
            QMessageBox.warning(
                self,
                "Randomizer Unavailable",
                "The randomizer microservice "
                "could not be reached."
            )

    # ---------------- Damage ----------------

    def calculate_damage(self):
        """
        Calculates the weapon's damage range and
        expected damage using the probability microservice.
        """
        weapon_damage = self.weapon.get(
            "damage_dice",
            "1d4"
        )

        ability_modifier = (
            self.get_weapon_modifier()
        )

        dice_notation = (
            f"{weapon_damage}"
            f"{ability_modifier:+d}"
        )

        try:
            response = requests.post(
                "http://localhost:8000/probability/dice",
                json={
                    "dice": dice_notation
                },
                timeout=2
            )

            response.raise_for_status()

            data = response.json()

            self.damage_label.setText(
                f'Damage: {dice_notation} | '
                f'Min: {data["min"]} | '
                f'Max: {data["max"]} | '
                f'Average: '
                f'{data["expected_value"]:.1f}'
            )

        except requests.RequestException:
            QMessageBox.warning(
                self,
                "Probability Service Unavailable",
                "The probability microservice "
                "could not be reached."
            )

    # ---------------- Navigation ----------------

    def return_to_character(self):
        """
        Returns to the character viewer.
        """
        self.parent_window.show()
        self.close()