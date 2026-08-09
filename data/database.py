# Author: Matthew Willingham
# Date: 07/28/2026
# Description: Database functions for users and characters

import os
import sqlite3
import hashlib
import secrets
from data.spell_data import SPELLS

# Stores the database in the root directory of the project
PROJECT_DIRECTORY = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATABASE_PATH = os.path.join(
    PROJECT_DIRECTORY,
    "dnd_manager.db"
)


def connect_database():
    """
    Creates and configures a connection to the SQLite database.
    SQLite rows are returned as objects so columns can be accessed by name instead of by index.
    """
    connection = sqlite3.connect(DATABASE_PATH)

    # Allows database columns to be accessed by their column name
    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    """
    Creates the required database tables
    """
    connection = connect_database()
    cursor = connection.cursor()

    # Each username can be unique. Password hashes and salts are stored
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            password_salt TEXT NOT NULL
        )
    """)

    # Each character belongs to one user through the user_id foreign key
    # Deleting a user deletes their characters
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS characters (
            character_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            level INTEGER NOT NULL DEFAULT 1,
            race TEXT NOT NULL,
            subrace TEXT,
            character_class TEXT NOT NULL,
            subclass TEXT,
            strength INTEGER NOT NULL DEFAULT 10,
            dexterity INTEGER NOT NULL DEFAULT 10,
            constitution INTEGER NOT NULL DEFAULT 10,
            intelligence INTEGER NOT NULL DEFAULT 10,
            wisdom INTEGER NOT NULL DEFAULT 10,
            charisma INTEGER NOT NULL DEFAULT 10,
            notes TEXT NOT NULL DEFAULT '',
            FOREIGN KEY (user_id)
                REFERENCES users(user_id)
                ON DELETE CASCADE
        )
    """)

    # Spell library table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS spells (
            spell_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            level INTEGER NOT NULL,
            school TEXT NOT NULL,
            casting_time TEXT NOT NULL,
            spell_range TEXT NOT NULL,
            duration TEXT NOT NULL,
            components TEXT,
            concentration INTEGER NOT NULL DEFAULT 0,
            ritual INTEGER NOT NULL DEFAULT 0,
            description TEXT NOT NULL
        )
    """)

    # Connects spells with characters
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS character_spells (
            character_id INTEGER NOT NULL,
            spell_id INTEGER NOT NULL,

            PRIMARY KEY (
                character_id,
                spell_id
            ),

            FOREIGN KEY (character_id)
                REFERENCES characters(character_id)
                ON DELETE CASCADE,

            FOREIGN KEY (spell_id)
                REFERENCES spells(spell_id)
                ON DELETE CASCADE
        )
    """)

    connection.commit()
    connection.close()


# ---------------- Password Functions ----------------

def hash_password(password, salt=None):
    """
    Creates a hash for a password.
    """
    if salt is None:
        salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        200000
    )

    return password_hash.hex(), salt


def verify_password(password, stored_hash, stored_salt):
    """
    Checks if the password matches the stored password hash
    """
    password_hash, unused_salt = hash_password(
        password,
        stored_salt
    )

    return secrets.compare_digest(
        password_hash,
        stored_hash
    )


# ---------------- User Functions ----------------

def create_user(username, password):
    """
    Validates account information and creates a new user profile
    """
    username = username.strip()

    if username == "":
        return False, "Username cannot be empty."

    if len(username) < 3:
        return False, "Username must contain at least 3 characters."

    if len(password) < 6:
        return False, "Password must contain at least 6 characters."

    password_hash, password_salt = hash_password(password)

    connection = connect_database()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO users (
                username,
                password_hash,
                password_salt
            )
            VALUES (?, ?, ?)
        """, (
            username,
            password_hash,
            password_salt
        ))

        connection.commit()

    # Constraint error for when the username is already present in the users table
    except sqlite3.IntegrityError:
        connection.close()

        return False, "That username already exists."

    connection.close()

    return True, "Account created successfully."


def authenticate_user(username, password):
    """
    Verifies a user's login credentials
    """
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            user_id,
            username,
            password_hash,
            password_salt
        FROM users
        WHERE username = ?
    """, (username.strip(),))

    user = cursor.fetchone()
    connection.close()

    if user is None:
        return None

    password_is_correct = verify_password(
        password,
        user["password_hash"],
        user["password_salt"]
    )

    if not password_is_correct:
        return None

    return {
        "user_id": user["user_id"],
        "username": user["username"]
    }

def delete_user(user_id):
    """
    Permanently deletes a user account
    """

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""DELETE FROM users WHERE user_id = ?""", (user_id,))

    connection.commit()
    connection.close()

# ---------------- Character Functions ----------------

def save_character(user_id, character):
    """
    Saves a newly created character for the specific user
    """
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO characters (
            user_id,
            name,
            level,
            race,
            subrace,
            character_class,
            subclass,
            strength,
            dexterity,
            constitution,
            intelligence,
            wisdom,
            charisma,
            notes
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        character["name"],
        character["level"],
        character["race"],
        character.get("subrace", ""),
        character["class"],
        character.get("subclass", ""),
        character.get("strength", 10),
        character.get("dexterity", 10),
        character.get("constitution", 10),
        character.get("intelligence", 10),
        character.get("wisdom", 10),
        character.get("charisma", 10),
        character.get("notes", "")
    ))

    connection.commit()
    connection.close()


def get_characters(user_id):
    """
    Retrieves all characters belonging to a specific user
    """
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM characters
        WHERE user_id = ?
        ORDER BY character_id
    """, (user_id,))

    rows = cursor.fetchall()
    connection.close()

    characters = []

    # Converts each SQLite row into dictionaries for the character manager and character viewer
    for row in rows:
        character = {
            "id": row["character_id"],
            "name": row["name"],
            "level": row["level"],
            "race": row["race"],
            "subrace": row["subrace"],
            "class": row["character_class"],
            "subclass": row["subclass"],
            "strength": row["strength"],
            "dexterity": row["dexterity"],
            "constitution": row["constitution"],
            "intelligence": row["intelligence"],
            "wisdom": row["wisdom"],
            "charisma": row["charisma"],
            "notes": row["notes"],
            "spells": [get_character_spells(row["character_id"])],
            "inventory": []                 # placeholder
        }

        characters.append(character)

    return characters


def update_character_notes(character_id, notes):
    """
    Updates the notes saved for a character
    """
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE characters
        SET notes = ?
        WHERE character_id = ?
    """, (
        notes,
        character_id
    ))

    connection.commit()
    connection.close()


def delete_character(character_id, user_id):
    """
    Deletes a character owned by the specific user
    """
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM characters
        WHERE character_id = ?
        AND user_id = ?
    """, (
        character_id,
        user_id
    ))

    connection.commit()
    connection.close()

# ---------------- Spell Functions ----------------

def save_spell (spell):
    """
    Saves a spell to the spell library
    """
    connection = connect_database()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO spells (
                name,
                level,
                school,
                casting_time,
                spell_range,
                duration,
                components,
                concentration,
                ritual,
                description
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            spell["name"],
            spell["level"],
            spell["school"],
            spell["casting_time"],
            spell["range"],
            spell["duration"],
            spell.get("compenents", ""),
            int(spell.get("concentration", False)),
            int(spell.get("ritual", False)),
            spell["description"]
        ))

        connection.commit()

    except sqlite3.IntegrityError:
        connection.close()
        return False

    connection.close()
    return True

def get_spells():
    """
    Retrieves spells from spell library
    """
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM spells
        ORDER BY level, name
    """)

    rows = cursor.fetchall()
    connection.close()

    spells = []

    for row in rows:
        spells.append({
            "id" : row["spell_id"],
            "name": row["name"],
            "level": row["level"],
            "school": row["school"],
            "casting_time": row["casting_time"],
            "range": row["spell_range"],
            "duration": row["duration"],
            "components": row["components"],
            "concentration": bool(row["concentration"]),
            "ritual": bool(row["ritual"]),
            "description": row["description"]
        })

    return spells

def get_spell(spell_id):
    """
    Retrieve one spell using spell_id
    """

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT *
    FROM spells
    WHERE spell_id = ?
    """, (spell_id,))

    row = cursor.fetchone()
    connection.close()

    if row is None:
        return None

    return {
        "id" : row["spell_id"],
        "name": row["name"],
        "level": row["level"],
        "school": row["school"],
        "casting_time": row["casting_time"],
        "range": row["spell_range"],
        "duration": row["duration"],
        "components": row["components"],
        "concentration": bool(row["concentration"]),
        "ritual": bool(row["ritual"]),
        "description": row["description"]
    }

def add_spell_to_character(character_id, spell_id):
    """
    Add a spell to a character's spells.
    """
    connection = connect_database()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO character_spells (
                character_id,
                spell_id
            )
            VALUES (?, ?)
        """, (
            character_id,
            spell_id
        ))

        connection.commit()

    except sqlite3.IntegrityError:
        connection.close()
        return False

    connection.close()
    return True

def remove_spell_from_character(character_id, spell_id):
    """
    Remove a spell from a character.
    """
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM character_spells
        WHERE character_id = ?
        AND spell_id = ?
    """, (
        character_id,
        spell_id
    ))

    connection.commit()
    connection.close()

def get_character_spells(character_id):
    """
    Retrieve spells known by a character.
    """
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT spells.*
        FROM spells

        JOIN character_spells
        ON spells.spell_id =
           character_spells.spell_id

        WHERE character_spells.character_id = ?

        ORDER BY spells.level, spells.name
    """, (character_id,))

    rows = cursor.fetchall()
    connection.close()

    spells = []

    for row in rows:
        spells.append({
            "id": row["spell_id"],
            "name": row["name"],
            "level": row["level"],
            "school": row["school"],
            "casting_time": row["casting_time"],
            "range": row["spell_range"],
            "duration": row["duration"],
            "components": row["components"],
            "concentration": bool(row["concentration"]),
            "ritual": bool(row["ritual"]),
            "description": row["description"]
        })

    return spells

def spell_initializer():
    """
    Add the base spell data to the database.
    """
    for spell in SPELLS:
        save_spell(spell)