#!/usr/bin/env python3
"""
Battleship Game - 1 Player vs Computer
Using Pyglet for better macOS compatibility
Features: Multi-language support (Romanian, English, French, German)
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, auto
from typing import Optional, Iterable

import json
import os
import random
import time

import pyglet
from pyglet import shapes, text


# ----------------------------
# Configuration / Constants
# ----------------------------

@dataclass(frozen=True)
class Config:
    board_size: int = 9
    cell_size: int = 50

    window_width: int = 1200
    window_height: int = 800
    min_width: int = 1000
    min_height: int = 700

    highscore_file: str = "battleship_highscore.json"


CFG = Config()

# RGBA colors (pyglet shapes use RGB ints; Labels use RGBA)
BG_COLOR = (245, 245, 220, 255)
BOARD_BG_COLOR = (232, 232, 232)
GRID_COLOR = (128, 128, 128)
BORDER_COLOR = (79, 79, 79)
TEXT_COLOR = (47, 79, 79, 255)

SHIP_COLOR = (139, 115, 85)         # RGB for shapes
HIT_COLOR = (255, 0, 0)             # RGB for shapes
MISS_COLOR = (0, 0, 0)              # RGB for shapes

BUTTON_COLOR = (139, 69, 19)
BUTTON_HOVER_COLOR = (160, 82, 45)
BUTTON_DISABLED_COLOR = (169, 169, 169)


# ----------------------------
# Multi-language strings
# (your original dict, unchanged; truncated here for brevity)
# Keep your full STRINGS dict as-is in your codebase.
# ----------------------------
STRINGS = {
    "en": {
        "title": "🚢 BATTLESHIP GAME 🚢",
        "leaderboard_title": "🏆 TOP 10 PLAYERS 🏆",
        "start_game": "🎮 START GAME",
        "change_language": "🌍 Change Language",
        "change_difficulty": "⚙️ Difficulty: {}",
        "difficulty_easy": "Easy",
        "difficulty_hard": "Hard",
        "exit": "🚪 EXIT",
        "player_board": "Your Fleet",
        "computer_board": "Shots Fired",
        "place_ships": "Place your ships!",
        "game_started": "Game started! Fire first!",
        "select_ship": "Selected: {} ({})",
        "rotation": "Rotation: {}",
        "rotation_horizontal": "Horizontal",
        "rotation_vertical": "Vertical",
        "all_ships_placed": "All ships placed! Press START GAME!",
        "placing_ships": "Place ships: {}/{}",
        "playing_status": "Time: {:.1f}s | Shots: {}",
        "hit": "Hit!",
        "miss": "Miss!",
        "player_won": "Congratulations! You won in {:.1f} seconds!",
        "computer_won": "Computer won! Your time: {:.1f} seconds",
        "rules": "Rules: Place ships, then fire first. First to destroy all enemy ships wins!",
        "ships": {
            "Cuirasat": "Battleship (4)",
            "Crucisator": "Cruiser (3)",
            "Distrugator": "Destroyer (2)",
            "Submarin": "Submarine (1)",
        },
        "current_language": "English",
        "congratulations": "Congratulations!",
        "enter_name": "Enter your name for the leaderboard:",
        "instructions": "Press Enter to save | Esc to cancel",
    },
    "ro": {
        "title": "🚢 JOC BATTLESHIP 🚢",
        "leaderboard_title": "🏆 TOP 10 JUCĂTORI 🏆",
        "start_game": "🎮 START JOC",
        "change_language": "🌍 Schimbă Limba",
        "change_difficulty": "⚙️ Dificultate: {}",
        "difficulty_easy": "Ușor",
        "difficulty_hard": "Greu",
        "exit": "🚪 IESIRE",
        "player_board": "Flota ta",
        "computer_board": "Lovituri trase",
        "place_ships": "Plasează navele tale!",
        "game_started": "Joc inceput! Trage primul!",
        "select_ship": "Selectat: {} ({})",
        "rotation": "Rotatie: {}",
        "rotation_horizontal": "Orizontala",
        "rotation_vertical": "Verticala",
        "all_ships_placed": "Toate navele plasate! Apasă START JOC!",
        "placing_ships": "Plaseaza navele: {}/{}",
        "playing_status": "Timp: {:.1f}s | Ture: {}",
        "hit": "Lovit!",
        "miss": "Ratat!",
        "player_won": "Felicitări! Ai câștigat în {:.1f} secunde!",
        "computer_won": "Computerul a câștigat! Timpul tău: {:.1f} secunde",
        "rules": "Reguli: Plasează navele, apoi trage primul. Primul care distruge toate navele adverse câștigă!",
        "ships": {
            "Cuirasat": "Cuirasat (4)",
            "Crucisator": "Crucisator (3)",
            "Distrugator": "Distrugator (2)",
            "Submarin": "Submarin (1)",
        },
        "current_language": "Română",
        "congratulations": "Felicitări!",
        "enter_name": "Introdu numele tău pentru clasament:",
        "instructions": "Apasă Enter pentru a salva | Esc pentru a renunța",
    },
    "fr": {
        "title": "🚢 JEU DE BATAILLE NAVALE 🚢",
        "leaderboard_title": "🏆 TOP 10 JOUEURS 🏆",
        "start_game": "🎮 COMMENCER",
        "change_language": "🌍 Changer de Langue",
        "change_difficulty": "⚙️ Difficulté: {}",
        "difficulty_easy": "Facile",
        "difficulty_hard": "Difficile",
        "exit": "🚪 QUITTER",
        "player_board": "Votre Flotte",
        "computer_board": "Tirs Effectués",
        "place_ships": "Placez vos navires!",
        "game_started": "Jeu commencé! Tirez en premier!",
        "select_ship": "Sélectionné: {} ({})",
        "rotation": "Rotation: {}",
        "rotation_horizontal": "Horizontale",
        "rotation_vertical": "Verticale",
        "all_ships_placed": "Tous les navires placés! Appuyez sur COMMENCER!",
        "placing_ships": "Placer navires: {}/{}",
        "playing_status": "Temps: {:.1f}s | Tirs: {}",
        "hit": "Touché!",
        "miss": "Raté!",
        "player_won": "Félicitations! Vous avez gagné en {:.1f} secondes!",
        "computer_won": "L'ordinateur a gagné! Votre temps: {:.1f} secondes",
        "rules": "Règles: Placez les navires, puis tirez en premier. Le premier à détruire tous les navires ennemis gagne!",
        "ships": {
            "Cuirasat": "Cuirassé (4)",
            "Crucisator": "Croiseur (3)",
            "Distrugator": "Destroyer (2)",
            "Submarin": "Sous-marin (1)",
        },
        "current_language": "Français",
        "congratulations": "Félicitations!",
        "enter_name": "Entrez votre nom pour le classement:",
        "instructions": "Appuyez sur Entrée pour sauvegarder | Échap pour annuler",
    },
    "de": {
        "title": "🚢 SCHIFFE VERSENKEN 🚢",
        "leaderboard_title": "🏆 TOP 10 SPIELER 🏆",
        "start_game": "🎮 SPIEL STARTEN",
        "change_language": "🌍 Sprache Wechseln",
        "change_difficulty": "⚙️ Schwierigkeit: {}",
        "difficulty_easy": "Einfach",
        "difficulty_hard": "Schwer",
        "exit": "🚪 BEENDEN",
        "player_board": "Ihre Flotte",
        "computer_board": "Abgefeuerte Schüsse",
        "place_ships": "Platzieren Sie Ihre Schiffe!",
        "game_started": "Spiel gestartet! Schießen Sie zuerst!",
        "select_ship": "Ausgewählt: {} ({})",
        "rotation": "Drehung: {}",
        "rotation_horizontal": "Horizontal",
        "rotation_vertical": "Vertikal",
        "all_ships_placed": "Alle Schiffe platziert! Drücken Sie SPIEL STARTEN!",
        "placing_ships": "Schiffe platzieren: {}/{}",
        "playing_status": "Zeit: {:.1f}s | Schüsse: {}",
        "hit": "Treffer!",
        "miss": "Verfehlt!",
        "player_won": "Glückwunsch! Sie haben in {:.1f} Sekunden gewonnen!",
        "computer_won": "Computer hat gewonnen! Ihre Zeit: {:.1f} Sekunden",
        "rules": "Regeln: Platzieren Sie Schiffe, dann schießen Sie zuerst. Der Erste, der alle feindlichen Schiffe zerstört, gewinnt!",
        "ships": {
            "Cuirasat": "Schlachtschiff (4)",
            "Crucisator": "Kreuzer (3)",
            "Distrugator": "Zerstörer (2)",
            "Submarin": "U-Boot (1)",
        },
        "current_language": "Deutsch",
        "congratulations": "Glückwunsch!",
        "enter_name": "Geben Sie Ihren Namen für die Rangliste ein:",
        "instructions": "Drücken Sie Enter zum Speichern | Esc zum Abbrechen",
    },
}


# ----------------------------
# Domain model
# ----------------------------

class Screen(Enum):
    LEADERBOARD = auto()
    GAME = auto()


class Phase(Enum):
    PLACING = auto()
    PLAYING = auto()
    FINISHED = auto()


class Rotation(Enum):
    H = "H"
    V = "V"


@dataclass(frozen=True)
class ShipSpec:
    key: str           # internal name: "Cuirasat", etc
    size: int


SHIP_SPECS: list[ShipSpec] = [
    ShipSpec("Cuirasat", 4),
    ShipSpec("Crucisator", 3),
    ShipSpec("Distrugator", 2),
    ShipSpec("Submarin", 1),
]


Cell = Optional[str]  # ship key or None
Coord = tuple[int, int]  # (row, col)


class GameLogic:
    """
    Pure rules/state. No pyglet here.
    """

    def __init__(self, board_size: int):
        self.n = board_size

        self.player_board: list[list[Cell]] = [[None] * self.n for _ in range(self.n)]
        self.computer_board: list[list[Cell]] = [[None] * self.n for _ in range(self.n)]

        # Track intact cells for each ship for fast destruction checks.
        self.player_ship_cells: dict[str, set[Coord]] = {s.key: set() for s in SHIP_SPECS}
        self.computer_ship_cells: dict[str, set[Coord]] = {s.key: set() for s in SHIP_SPECS}

        # Track original ship cells for proper destruction highlighting
        self.player_ship_original_cells: dict[str, set[Coord]] = {s.key: set() for s in SHIP_SPECS}
        self.computer_ship_original_cells: dict[str, set[Coord]] = {s.key: set() for s in SHIP_SPECS}

        self.player_shots = 0
        self.computer_shots = 0
        self.player_hits = 0
        self.computer_hits = 0

        # IMPORTANT FIX: separate histories
        self.player_shots_history: set[Coord] = set()    # shots fired by player at computer
        self.computer_shots_history: set[Coord] = set()  # shots fired by computer at player

        self.game_over = False
        self.winner: Optional[str] = None  # "player" | "computer" | None

        self.total_ship_cells = sum(s.size for s in SHIP_SPECS)

    def _cells_for_placement(self, row: int, col: int, size: int, rot: Rotation) -> list[Coord]:
        if rot == Rotation.H:
            return [(row, col + i) for i in range(size)]
        return [(row + i, col) for i in range(size)]

    def _in_bounds(self, cells: Iterable[Coord]) -> bool:
        for r, c in cells:
            if not (0 <= r < self.n and 0 <= c < self.n):
                return False
        return True

    def _empty(self, board: list[list[Cell]], cells: Iterable[Coord]) -> bool:
        for r, c in cells:
            if board[r][c] is not None:
                return False
        return True

    def place_ship(self, *, board: list[list[Cell]], ship_cells: dict[str, set[Coord]],
                   ship_original_cells: dict[str, set[Coord]],
                   ship_key: str, row: int, col: int, rot: Rotation) -> bool:
        spec = next(s for s in SHIP_SPECS if s.key == ship_key)
        cells = self._cells_for_placement(row, col, spec.size, rot)

        if not self._in_bounds(cells):
            return False
        if not self._empty(board, cells):
            return False
        # Note: Removed the check for already placed ships to allow systematic fallback

        for r, c in cells:
            board[r][c] = ship_key
            ship_cells[ship_key].add((r, c))
            ship_original_cells[ship_key].add((r, c))
        return True

    def place_computer_ships(self) -> None:
        # Clear any existing ships first
        self.computer_board = [[None] * self.n for _ in range(self.n)]
        self.computer_ship_cells = {s.key: set() for s in SHIP_SPECS}
        self.computer_ship_original_cells = {s.key: set() for s in SHIP_SPECS}

        # Try larger ships first (better success rate)
        sorted_specs = sorted(SHIP_SPECS, key=lambda s: s.size, reverse=True)

        for spec in sorted_specs:
            placed = False
            attempts = 0

            # Try more attempts for larger ships
            max_attempts = 200 if spec.size >= 3 else 100

            while not placed and attempts < max_attempts:
                attempts += 1
                rot = random.choice([Rotation.H, Rotation.V])

                if rot == Rotation.H:
                    # Horizontal placement - ensure ship fits in row
                    row = random.randint(0, self.n - 1)
                    col = random.randint(0, self.n - spec.size)
                else:
                    # Vertical placement - ensure ship fits in column
                    row = random.randint(0, self.n - spec.size)
                    col = random.randint(0, self.n - 1)

                placed = self.place_ship(
                    board=self.computer_board,
                    ship_cells=self.computer_ship_cells,
                    ship_original_cells=self.computer_ship_original_cells,
                    ship_key=spec.key,
                    row=row,
                    col=col,
                    rot=rot,
                )

                if not placed and attempts >= max_attempts - 1:
                    # If still failing, try a different approach - scan for valid positions
                    placed = self._place_ship_systematically(spec)

    def _place_ship_systematically(self, spec: ShipSpec) -> bool:
        """
        Systematic placement fallback when random placement fails.
        Scans the board row by row to find a valid position.
        """
        # Try all positions systematically
        for row in range(self.n):
            for col in range(self.n):
                for rot in [Rotation.H, Rotation.V]:
                    # Check if ship fits at this position
                    if rot == Rotation.H:
                        if col + spec.size > self.n:
                            continue  # Ship doesn't fit horizontally
                    else:
                        if row + spec.size > self.n:
                            continue  # Ship doesn't fit vertically

                    # Check if position is empty
                    cells = self._cells_for_placement(row, col, spec.size, rot)
                    if self._empty(self.computer_board, cells):
                        # Place the ship
                        placed = self.place_ship(
                            board=self.computer_board,
                            ship_cells=self.computer_ship_cells,
                            ship_original_cells=self.computer_ship_original_cells,
                            ship_key=spec.key,
                            row=row,
                            col=col,
                            rot=rot,
                        )
                        if placed:
                            return True
        return False

    def player_place(self, ship_key: str, row: int, col: int, rot: Rotation) -> bool:
        return self.place_ship(
            board=self.player_board,
            ship_cells=self.player_ship_cells,
            ship_original_cells=self.player_ship_original_cells,
            ship_key=ship_key,
            row=row,
            col=col,
            rot=rot,
        )

    def player_shoot(self, row: int, col: int) -> tuple[str, Optional[str], Optional[set[Coord]]]:
        """
        Returns: (result, ship_key, destroyed_cells)
        result: "hit", "miss", "destroyed", "already_shot", "finished"
        ship_key: the ship that was hit (if any)
        destroyed_cells: all cells of the destroyed ship (if destroyed)
        """
        if self.game_over:
            return "finished", None, None
        if (row, col) in self.player_shots_history:
            return "already_shot", None, None

        self.player_shots_history.add((row, col))
        self.player_shots += 1

        ship = self.computer_board[row][col]
        if ship is None:
            return "miss", None, None

        # hit
        self.player_hits += 1
        self.computer_board[row][col] = None
        self.computer_ship_cells[ship].discard((row, col))

        destroyed = len(self.computer_ship_cells[ship]) == 0
        destroyed_cells = None

        if destroyed:
            # Get all cells that were part of this ship
            destroyed_cells = self._get_ship_cells_before_destruction(ship, self.computer_ship_original_cells)

        if self.player_hits >= self.total_ship_cells:
            self.game_over = True
            self.winner = "player"

        return ("destroyed" if destroyed else "hit"), ship, destroyed_cells

    def _get_ship_cells_before_destruction(self, ship_key: str, ship_original_cells: dict[str, set[Coord]]) -> set[Coord]:
        """
        Get all cells that were part of a ship before it was destroyed.
        """
        return ship_original_cells[ship_key]

    def computer_shoot(self, row: int, col: int) -> tuple[str, Optional[set[Coord]]]:
        if self.game_over:
            return "finished", None
        if (row, col) in self.computer_shots_history:
            return "already_shot", None

        self.computer_shots_history.add((row, col))
        self.computer_shots += 1

        ship = self.player_board[row][col]
        if ship is None:
            return "miss", None

        self.computer_hits += 1
        self.player_board[row][col] = None
        self.player_ship_cells[ship].discard((row, col))

        destroyed = len(self.player_ship_cells[ship]) == 0
        destroyed_cells = None

        if destroyed:
            destroyed_cells = self._get_ship_cells_before_destruction(ship, self.player_ship_original_cells)

        if self.computer_hits >= self.total_ship_cells:
            self.game_over = True
            self.winner = "computer"

        return ("destroyed" if destroyed else "hit"), destroyed_cells


# ----------------------------
# UI helpers
# ----------------------------

@dataclass
class Button:
    cx: int
    cy: int
    text_value: str
    enabled: bool = True
    hover: bool = False

    # computed
    x: int = 0
    y: int = 0
    w: int = 0
    h: int = 0
    label: Optional[text.Label] = None

    def rebuild(self) -> None:
        # Recreate label so content_width/height match current text/language.
        self.label = text.Label(
            self.text_value,
            font_name="Arial",
            font_size=12,
            x=self.cx,
            y=self.cy,
            anchor_x="center",
            anchor_y="center",
            color=(255, 255, 255, 255),
        )
        self.w = self.label.content_width + 40
        self.h = self.label.content_height + 20
        self.x = self.cx - self.w // 2
        self.y = self.cy - self.h // 2

    def hit_test(self, px: int, py: int) -> bool:
        return self.enabled and (self.x <= px <= self.x + self.w and self.y <= py <= self.y + self.h)

    def draw(self) -> None:
        if not self.label:
            self.rebuild()

        if not self.enabled:
            color = BUTTON_DISABLED_COLOR
        else:
            color = BUTTON_HOVER_COLOR if self.hover else BUTTON_COLOR

        shapes.Rectangle(self.x, self.y, self.w, self.h, color=color).draw()
        self.label.draw()


class BoardView:
    """
    Draws a grid board at (x, y). Static grid + axis labels created once.
    Dynamic markers are drawn each frame.
    """

    def __init__(self, *, x: int, y: int, title: str):
        self.x = x
        self.y = y
        self.title = title

        self._title_label = text.Label(
            self.title,
            font_name="Arial",
            font_size=14,
            x=self.x + CFG.board_size * CFG.cell_size // 2,
            y=self.y + CFG.board_size * CFG.cell_size + 20,
            anchor_x="center",
            anchor_y="center",
            color=TEXT_COLOR,
        )
        self._axis_labels: list[text.Label] = []
        self._static_batch = pyglet.graphics.Batch()
        self._static_shapes: list[shapes.ShapeBase] = []

        self._build_static()

        # dynamic state
        self.hits: set[tuple[int, int]] = set()   # (row, col)
        self.misses: set[tuple[int, int]] = set()
        self.destroyed_cells: set[tuple[int, int]] = set()

    def _build_static(self) -> None:
        n = CFG.board_size
        cs = CFG.cell_size

        # grid lines
        for i in range(n + 1):
            self._static_shapes.append(
                shapes.Line(self.x + i * cs, self.y, self.x + i * cs, self.y + n * cs, color=GRID_COLOR, batch=self._static_batch)
            )
            self._static_shapes.append(
                shapes.Line(self.x, self.y + i * cs, self.x + n * cs, self.y + i * cs, color=GRID_COLOR, batch=self._static_batch)
            )

        # border
        self._static_shapes.append(shapes.Line(self.x, self.y, self.x, self.y + n * cs, color=BORDER_COLOR, batch=self._static_batch))
        self._static_shapes.append(shapes.Line(self.x, self.y + n * cs, self.x + n * cs, self.y + n * cs, color=BORDER_COLOR, batch=self._static_batch))
        self._static_shapes.append(shapes.Line(self.x + n * cs, self.y + n * cs, self.x + n * cs, self.y, color=BORDER_COLOR, batch=self._static_batch))
        self._static_shapes.append(shapes.Line(self.x + n * cs, self.y, self.x, self.y, color=BORDER_COLOR, batch=self._static_batch))

        # axis labels
        letters = "ABCDEFGHI"[:n]
        for i, letter in enumerate(letters):
            self._axis_labels.append(
                text.Label(
                    letter,
                    font_name="Arial",
                    font_size=10,
                    x=self.x + (i + 0.5) * cs,
                    y=self.y - 10,
                    anchor_x="center",
                    anchor_y="center",
                    color=TEXT_COLOR,
                )
            )
        for i in range(1, n + 1):
            self._axis_labels.append(
                text.Label(
                    str(i),
                    font_name="Arial",
                    font_size=10,
                    x=self.x - 10,
                    y=self.y + (i - 0.5) * cs,
                    anchor_x="center",
                    anchor_y="center",
                    color=TEXT_COLOR,
                )
            )

    def set_title(self, title: str) -> None:
        self.title = title
        self._title_label.text = title

    def point_in_board(self, px: int, py: int) -> bool:
        n = CFG.board_size
        cs = CFG.cell_size
        return self.x <= px <= self.x + n * cs and self.y <= py <= self.y + n * cs

    def cell_from_point(self, px: int, py: int) -> tuple[int, int]:
        cs = CFG.cell_size
        col = int((px - self.x) // cs)
        row = int((py - self.y) // cs)
        return row, col

    def draw(self) -> None:
        # background fill
        shapes.Rectangle(self.x, self.y, CFG.board_size * CFG.cell_size, CFG.board_size * CFG.cell_size, color=BOARD_BG_COLOR).draw()

        self._title_label.x = self.x + CFG.board_size * CFG.cell_size // 2
        self._title_label.y = self.y + CFG.board_size * CFG.cell_size + 20
        self._title_label.draw()

        self._static_batch.draw()
        for lbl in self._axis_labels:
            lbl.draw()

        # destroyed cells under markers
        for r, c in self.destroyed_cells:
            shapes.Rectangle(
                self.x + c * CFG.cell_size,
                self.y + r * CFG.cell_size,
                CFG.cell_size,
                CFG.cell_size,
                color=(255, 0, 0),
            ).draw()

        # hits (X)
        for r, c in self.hits:
            cx = self.x + c * CFG.cell_size + CFG.cell_size // 2
            cy = self.y + r * CFG.cell_size + CFG.cell_size // 2
            size = CFG.cell_size // 3
            shapes.Line(cx - size, cy - size, cx + size, cy + size, color=HIT_COLOR).draw()
            shapes.Line(cx - size, cy + size, cx + size, cy - size, color=HIT_COLOR).draw()

        # misses (dot)
        for r, c in self.misses:
            cx = self.x + c * CFG.cell_size + CFG.cell_size // 2
            cy = self.y + r * CFG.cell_size + CFG.cell_size // 2
            shapes.Circle(cx, cy, CFG.cell_size // 6, color=MISS_COLOR).draw()


# ----------------------------
# App (Controller + View composition)
# ----------------------------

class BattleshipApp:
    def __init__(self):
        self.window = pyglet.window.Window(
            width=CFG.window_width,
            height=CFG.window_height,
            caption="Battleship",
            resizable=True,
        )
        self.window.set_minimum_size(CFG.min_width, CFG.min_height)
        pyglet.gl.glClearColor(*[c / 255 for c in BG_COLOR])

        self.lang_keys = ["en", "ro", "fr", "de"]
        self.lang = "en"
        self.s = STRINGS[self.lang]

        # Difficulty setting
        self.difficulty = "easy"  # "easy" or "hard"

        # Hard mode AI state
        self.ai_target_mode = False  # Whether AI is targeting a hit ship
        self.ai_target_queue: list[Coord] = []  # Adjacent cells to try

        self.screen = Screen.LEADERBOARD
        self.phase = Phase.PLACING

        self.highscore = {"players": []}
        self._load_highscore()

        self.game = GameLogic(CFG.board_size)
        self.game.place_computer_ships()

        # placement state
        self.selected_ship_index = 0
        self.rotation = Rotation.H

        self.mouse_x = 0
        self.mouse_y = 0

        # UI labels
        self.title_label = text.Label(
            self.s["title"],
            font_name="Arial",
            font_size=24,
            x=self.window.width // 2,
            y=self.window.height - 30,
            anchor_x="center",
            anchor_y="center",
            color=TEXT_COLOR,
        )
        self.status_label = text.Label(
            self.s["place_ships"],
            font_name="Arial",
            font_size=14,
            x=self.window.width // 2,
            y=self.window.height - 60,
            anchor_x="center",
            anchor_y="center",
            color=(255, 255, 255, 255),
        )

        # Leaderboard UI
        self.lb_title = text.Label(
            self.s["leaderboard_title"],
            font_name="Arial",
            font_size=28,
            x=self.window.width // 2,
            y=self.window.height - 80,
            anchor_x="center",
            anchor_y="center",
            color=TEXT_COLOR,
        )
        self.lb_rules = text.Label(
            self.s["rules"],
            font_name="Arial",
            font_size=12,
            x=self.window.width // 2,
            y=60,
            anchor_x="center",
            anchor_y="center",
            color=TEXT_COLOR,
        )
        self.lb_lines: list[text.Label] = []
        self._rebuild_leaderboard_lines()

        # Buttons - positioned dynamically based on highscore entries
        button_y = self._calculate_button_position()
        self.start_btn = Button(self.window.width // 2 - 200, button_y, self.s["start_game"])
        self.lang_btn = Button(self.window.width // 2, button_y, self.s["change_language"])
        difficulty_text = self.s["difficulty_easy"] if self.difficulty == "easy" else self.s["difficulty_hard"]
        self.difficulty_btn = Button(self.window.width // 2, button_y - 60, self.s["change_difficulty"].format(difficulty_text))
        self.exit_btn = Button(self.window.width // 2 + 200, button_y, self.s["exit"])
        
        # Author/License label
        self.author_label = text.Label(
            "Author: Mazilu Mircea; MIT License © 2025",
            font_name="Arial",
            font_size=10,
            x=self.window.width - 10,
            y=10,
            anchor_x="right",
            anchor_y="bottom",
            color=TEXT_COLOR,
        )

        # In-game control buttons
        self.ship_buttons: list[Button] = []
        self.rotation_btn = Button(0, 0, "")
        self.play_btn = Button(0, 0, "")

        self._build_game_buttons()

        # Boards
        self.player_view = BoardView(x=50, y=100, title=self.s["player_board"])
        self.computer_view = BoardView(x=self.window.width // 2 + 50, y=100, title=self.s["computer_board"])

        # Timer
        self.start_time: Optional[float] = None

        # Events
        self.window.push_handlers(
            on_draw=self.on_draw,
            on_mouse_motion=self.on_mouse_motion,
            on_mouse_press=self.on_mouse_press,
            on_mouse_release=self.on_mouse_release,
            on_key_press=self.on_key_press,
            on_text=self.on_text,
            on_resize=self.on_resize,
        )

    # -------- persistence --------

    def _load_highscore(self) -> None:
        try:
            if os.path.exists(CFG.highscore_file):
                with open(CFG.highscore_file, "r", encoding="utf-8") as f:
                    self.highscore = json.load(f) or {"players": []}
            else:
                self.highscore = {"players": []}
        except Exception:
            self.highscore = {"players": []}
        # Set debug mode from highscore, default to False
        self.debug = self.highscore.get("debug", False)

    def _save_highscore(self) -> None:
        try:
            with open(CFG.highscore_file, "w", encoding="utf-8") as f:
                json.dump(self.highscore, f, indent=2, ensure_ascii=False)
        except Exception:
            pass

    # -------- UI rebuild helpers --------

    def _rebuild_leaderboard_lines(self) -> None:
        self.lb_lines.clear()
        players = self.highscore.get("players", [])
        if not players:
            return

        sorted_players = sorted(players, key=lambda p: (-p.get("wins", 0), p.get("best_time", 999999)))

        header_text = "POS  NAME            WINS  BEST    LAST"
        self.lb_lines.append(
            text.Label(
                header_text,
                font_name="Courier New",
                font_size=12,
                x=self.window.width // 2,
                y=self.window.height - 150,
                anchor_x="center",
                anchor_y="center",
                color=TEXT_COLOR,
            )
        )

        for i, p in enumerate(sorted_players[:10]):
            line = f"{i+1:2d}.  {p['name'][:15]:15s} {p.get('wins', 0):4d}  {p.get('best_time', 0.0):5.1f}s  {p.get('last_played', '-')}"
            self.lb_lines.append(
                text.Label(
                    line,
                    font_name="Courier New",
                    font_size=12,
                    x=self.window.width // 2,
                    y=self.window.height - 180 - i * 25,
                    anchor_x="center",
                    anchor_y="center",
                    color=TEXT_COLOR,
                )
            )

    def _build_game_buttons(self) -> None:
        # Bottom controls
        y = 50
        start_x = 100

        self.ship_buttons = []
        for i, spec in enumerate(SHIP_SPECS):
            b = Button(start_x + i * 150, y, self.s["ships"][spec.key])
            b.rebuild()
            self.ship_buttons.append(b)

        self.rotation_btn = Button(start_x + 650, y, self._rotation_text())
        self.rotation_btn.rebuild()

        self.play_btn = Button(start_x + 850, y, self.s["start_game"])
        self.play_btn.rebuild()

        self.start_btn.rebuild()
        self.lang_btn.rebuild()
        self.exit_btn.rebuild()

    def _rotation_text(self) -> str:
        rot = self.s["rotation_horizontal"] if self.rotation == Rotation.H else self.s["rotation_vertical"]
        return self.s["rotation"].format(rot)

    def _apply_language(self) -> None:
        self.s = STRINGS[self.lang]
        self.title_label.text = self.s["title"]
        self.lb_title.text = self.s["leaderboard_title"]
        self.lb_rules.text = self.s["rules"]

        self.start_btn.text_value = self.s["start_game"]
        self.lang_btn.text_value = self.s["change_language"]
        self.exit_btn.text_value = self.s["exit"]

        self.player_view.set_title(self.s["player_board"])
        self.computer_view.set_title(self.s["computer_board"])

        self._build_game_buttons()
        self._rebuild_leaderboard_lines()
        self._update_status_text()

    # -------- state helpers --------

    def _placed_ship_keys(self) -> set[str]:
        return {k for k, cells in self.game.player_ship_cells.items() if cells}

    def _all_ships_placed(self) -> bool:
        return len(self._placed_ship_keys()) == len(SHIP_SPECS)

    def _auto_select_next_ship(self) -> None:
        """Auto-select the next unplaced ship"""
        placed = self._placed_ship_keys()
        for i, spec in enumerate(SHIP_SPECS):
            if spec.key not in placed:
                self.selected_ship_index = i
                self.status_label.text = self.s["select_ship"].format(self.s["ships"][spec.key], spec.size)
                break

    def _update_status_text(self) -> None:
        if self.screen == Screen.LEADERBOARD:
            return

        if self.phase == Phase.PLACING:
            placed = len(self._placed_ship_keys())
            total = len(SHIP_SPECS)
            self.status_label.text = self.s["placing_ships"].format(placed, total)
            if self._all_ships_placed():
                self.status_label.text = self.s["all_ships_placed"]
        elif self.phase == Phase.PLAYING:
            assert self.start_time is not None
            elapsed = time.time() - self.start_time
            self.status_label.text = self.s["playing_status"].format(elapsed, self.game.player_shots)

    # -------- event handlers --------

    def on_draw(self):
        self.window.clear()

        if self.screen == Screen.LEADERBOARD:
            self._draw_leaderboard()
        else:
            self._draw_game()

    def _draw_leaderboard(self) -> None:
        self.lb_title.x = self.window.width // 2
        self.lb_title.y = self.window.height - 80
        self.lb_rules.x = self.window.width // 2
        self.lb_rules.y = 60

        self.lb_title.draw()
        self.lb_rules.draw()

        self.start_btn.draw()
        self.lang_btn.draw()
        self.difficulty_btn.draw()
        self.exit_btn.draw()
        
        # Draw author/license label
        self.author_label.x = self.window.width - 10
        self.author_label.y = 10
        self.author_label.draw()

        for lbl in self.lb_lines:
            # keep centered on resize
            lbl.x = self.window.width // 2
            lbl.draw()

    def _draw_game(self) -> None:
        # top labels
        self.title_label.x = self.window.width // 2
        self.title_label.y = self.window.height - 30
        self.title_label.draw()

        shapes.Rectangle(0, self.window.height - 80, self.window.width, 30, color=(63, 63, 63)).draw()
        self.status_label.x = self.window.width // 2
        self.status_label.y = self.window.height - 60
        self.status_label.draw()

        # boards
        self.computer_view.draw()
        self.player_view.draw()

        # show player's placed ships (solid rectangles)
        for spec in SHIP_SPECS:
            cells = self.game.player_ship_cells[spec.key]
            if not cells:
                continue
            # draw as per-cell rectangles; simple and correct
            for r, c in cells:
                shapes.Rectangle(
                    self.player_view.x + c * CFG.cell_size,
                    self.player_view.y + r * CFG.cell_size,
                    CFG.cell_size,
                    CFG.cell_size,
                    color=SHIP_COLOR,
                ).draw()

        # placement preview (semi-transparent) only while placing
        if self.phase == Phase.PLACING and self.player_view.point_in_board(self.mouse_x, self.mouse_y):
            r, c = self.player_view.cell_from_point(self.mouse_x, self.mouse_y)
            spec = SHIP_SPECS[self.selected_ship_index]
            preview_cells = self.game._cells_for_placement(r, c, spec.size, self.rotation)
            # only draw in-bounds cells (visual hint)
            for pr, pc in preview_cells:
                if 0 <= pr < CFG.board_size and 0 <= pc < CFG.board_size:
                    # pyglet shapes don't do alpha easily; a lighter color is fine for preview
                    shapes.Rectangle(
                        self.player_view.x + pc * CFG.cell_size,
                        self.player_view.y + pr * CFG.cell_size,
                        CFG.cell_size,
                        CFG.cell_size,
                        color=(SHIP_COLOR[0], SHIP_COLOR[1], SHIP_COLOR[2]),
                    ).draw()

        # buttons - only show during placement phase
        if self.phase == Phase.PLACING:
            placed = self._placed_ship_keys()
            for i, spec in enumerate(SHIP_SPECS):
                b = self.ship_buttons[i]
                b.enabled = spec.key not in placed
                b.draw()

            self.rotation_btn.text_value = self._rotation_text()
            self.rotation_btn.rebuild()
            self.rotation_btn.draw()

            self.play_btn.draw()

    def on_mouse_motion(self, x, y, dx, dy):
        self.mouse_x, self.mouse_y = x, y

        if self.screen == Screen.LEADERBOARD:
            for b in (self.start_btn, self.lang_btn, self.difficulty_btn, self.exit_btn):
                b.hover = b.hit_test(x, y)
        else:
            for b in self.ship_buttons + [self.rotation_btn, self.play_btn]:
                b.hover = b.hit_test(x, y)

    def on_mouse_press(self, x, y, button, modifiers):
        if self.screen == Screen.LEADERBOARD:
            if self.start_btn.hit_test(x, y):
                self.screen = Screen.GAME
                self.phase = Phase.PLACING
                self._update_status_text()
                return
            if self.lang_btn.hit_test(x, y):
                self._cycle_language()
                return
            if self.difficulty_btn.hit_test(x, y):
                self._cycle_difficulty()
                return
            if self.exit_btn.hit_test(x, y):
                self.window.close()
                return

        # Game screen input
        if self.phase == Phase.PLACING:
            # Ignore left-click when it's part of a right-click gesture (macOS)
            if button == pyglet.window.mouse.LEFT and modifiers & pyglet.window.key.MOD_CTRL and self.player_view.point_in_board(x, y):
                return  # This is part of a right-click; ignore to prevent unwanted placement

            # ship selection buttons
            for i, b in enumerate(self.ship_buttons):
                if b.hit_test(x, y):
                    self.selected_ship_index = i
                    spec = SHIP_SPECS[i]
                    self.status_label.text = self.s["select_ship"].format(self.s["ships"][spec.key], spec.size)
                    return

            if self.rotation_btn.hit_test(x, y):
                self.rotation = Rotation.V if self.rotation == Rotation.H else Rotation.H
                self._update_status_text()
                return

            if self.play_btn.hit_test(x, y):
                if not self._all_ships_placed():
                    # keep message localised-ish; add proper string later if desired
                    self.status_label.text = "Place all ships before starting!"
                    return
                self.phase = Phase.PLAYING
                self.start_time = time.time()
                self.status_label.text = self.s["game_started"]
                return

            # placement click on board - only with LEFT mouse button
            if button == pyglet.window.mouse.LEFT and self.player_view.point_in_board(x, y):
                row, col = self.player_view.cell_from_point(x, y)
                spec = SHIP_SPECS[self.selected_ship_index]
                placed_ok = self.game.player_place(spec.key, row, col, self.rotation)
                if not placed_ok:
                    self.status_label.text = "Cannot place ship here!"
                else:
                    # Auto-select next unplaced ship
                    self._auto_select_next_ship()
                    # Auto-start game if all ships placed
                    if self._all_ships_placed():
                        self.phase = Phase.PLAYING
                        self.start_time = time.time()
                        self.status_label.text = self.s["game_started"]
                self._update_status_text()
                return

        if self.phase == Phase.PLAYING:
            # player shoots at computer board - only with LEFT mouse button
            if button == pyglet.window.mouse.LEFT and self.computer_view.point_in_board(x, y):
                row, col = self.computer_view.cell_from_point(x, y)
                res = self.game.player_shoot(row, col)

                if res[0] == "already_shot":
                    self.status_label.text = "Already shot there!"
                    return
                if res[0] in ("hit", "destroyed"):
                    self.computer_view.hits.add((row, col))
                    self.status_label.text = self.s["hit"]
                    if res[0] == "destroyed" and res[2]:
                        # Mark all cells of the destroyed ship as destroyed
                        self.computer_view.destroyed_cells.update(res[2])
                else:
                    self.computer_view.misses.add((row, col))
                    self.status_label.text = self.s["miss"]

                if self.game.game_over:
                    self._finish_game()
                    return

                # computer turn after small delay
                pyglet.clock.schedule_once(lambda dt: self._computer_turn(), 0.4)

    def on_resize(self, width, height):
        # reposition leaderboard buttons dynamically based on highscore entries
        button_y = self._calculate_button_position()
        self.start_btn.cx = width // 2 - 200
        self.lang_btn.cx = width // 2
        self.difficulty_btn.cx = width // 2
        self.exit_btn.cx = width // 2 + 200
        self.start_btn.cy = button_y
        self.lang_btn.cy = button_y
        self.difficulty_btn.cy = button_y - 60
        self.exit_btn.cy = button_y
        self.start_btn.rebuild()
        self.lang_btn.rebuild()
        self.difficulty_btn.rebuild()
        self.exit_btn.rebuild()

        # reposition boards
        self.player_view.x = 50
        self.player_view.y = 100
        self.computer_view.x = width // 2 + 50
        self.computer_view.y = 100

        # Note: BoardView static grid depends on x/y; simplest is recreate views
        # to keep this sample clean. If you want, you can refactor BoardView to
        # rebuild its static batch when moved.
        self.player_view = BoardView(x=self.player_view.x, y=self.player_view.y, title=self.s["player_board"])
        self.computer_view = BoardView(x=self.computer_view.x, y=self.computer_view.y, title=self.s["computer_board"])

        self._rebuild_leaderboard_lines()

    def on_mouse_release(self, x, y, button, modifiers):
        # Right-click rotation - only if clicking on the player board
        # Special handling for Mac where right-click (Ctrl+Click) can trigger both left and right
        if self.phase == Phase.PLACING and button == pyglet.window.mouse.RIGHT:
            # Check if this is a Mac-style right-click (Ctrl modifier)
            # and if we're on the player board
            if self.player_view.point_in_board(x, y):
                # Only rotate if Ctrl is held (Mac right-click) or if it's a pure right-click
                if modifiers & pyglet.window.key.MOD_CTRL or not (modifiers & pyglet.window.key.MOD_ALT):
                    self.rotation = Rotation.V if self.rotation == Rotation.H else Rotation.H
                    self._update_status_text()

    def on_key_press(self, symbol, modifiers):
        # Handle Enter and Escape in name dialog
        if hasattr(self, '_dialog_state') and self._dialog_state["showing"]:
            if symbol == pyglet.window.key.ENTER:
                self._save_name_to_highscore(self._dialog_state["name"])
            elif symbol == pyglet.window.key.ESCAPE:
                self._dialog_state["showing"] = False
                self.on_draw = self._original_on_draw
        return True

    def on_text(self, text):
        # Handle text input for name dialog
        if hasattr(self, '_dialog_state') and self._dialog_state["showing"]:
            if text == '\r':  # Enter key
                return
            elif text == '\x08':  # Backspace
                if self._dialog_state["name"]:
                    self._dialog_state["name"] = self._dialog_state["name"][:-1]
            elif text.isalnum() or text in " -_.":
                self._dialog_state["name"] += text
        return True

    # -------- turn handling --------

    def _computer_turn(self) -> None:
        if self.phase != Phase.PLAYING or self.game.game_over:
            return

        row, col = self._get_computer_shot()

        res = self.game.computer_shoot(row, col)
        result, destroyed_cells = res
        
        if result in ("hit", "destroyed"):
            self.player_view.hits.add((row, col))
            
            if self.difficulty == "hard":
                if result == "hit":
                    # Hit but not destroyed - add adjacent cells to target queue
                    self.ai_target_mode = True
                    self._add_adjacent_targets(row, col)
                elif result == "destroyed":
                    # Ship destroyed - clear target queue and exit target mode
                    self.ai_target_queue.clear()
                    self.ai_target_mode = False
                    if destroyed_cells:
                        self.player_view.destroyed_cells.update(destroyed_cells)
            else:
                if result == "destroyed" and destroyed_cells:
                    self.player_view.destroyed_cells.update(destroyed_cells)
                    
            self.status_label.text = "Computer hit!"
        else:
            self.player_view.misses.add((row, col))
            self.status_label.text = "Computer miss!"

        if self.game.game_over:
            self._finish_game()
        else:
            self._update_status_text()

    def _get_computer_shot(self) -> Coord:
        """Get the next shot for the computer based on difficulty"""
        if self.difficulty == "easy":
            # Easy mode: random shots
            while True:
                row = random.randint(0, CFG.board_size - 1)
                col = random.randint(0, CFG.board_size - 1)
                if (row, col) not in self.game.computer_shots_history:
                    return (row, col)
        else:
            # Hard mode: smart targeting
            if self.ai_target_mode and self.ai_target_queue:
                # Try targets from queue first
                while self.ai_target_queue:
                    target = self.ai_target_queue.pop(0)
                    if target not in self.game.computer_shots_history:
                        return target
                # Queue exhausted, switch back to random
                self.ai_target_mode = False
            
            # Random shot
            while True:
                row = random.randint(0, CFG.board_size - 1)
                col = random.randint(0, CFG.board_size - 1)
                if (row, col) not in self.game.computer_shots_history:
                    return (row, col)

    def _add_adjacent_targets(self, row: int, col: int) -> None:
        """Add adjacent cells to the target queue for hard mode AI"""
        # Check all 4 directions (up, down, left, right)
        adjacent = [
            (row - 1, col),  # up
            (row + 1, col),  # down
            (row, col - 1),  # left
            (row, col + 1),  # right
        ]
        
        for r, c in adjacent:
            # Check if in bounds and not already shot
            if (0 <= r < CFG.board_size and 0 <= c < CFG.board_size and
                (r, c) not in self.game.computer_shots_history and
                (r, c) not in self.ai_target_queue):
                self.ai_target_queue.append((r, c))

    def _finish_game(self) -> None:
        self.phase = Phase.FINISHED
        elapsed = (time.time() - self.start_time) if self.start_time else 0.0

        # Save debug output to file before game ends if debug is enabled
        if self.debug:
            self._save_debug_log(elapsed)

        if self.game.winner == "player":
            print(self.s["player_won"].format(elapsed))
            self._record_win(elapsed)
        else:
            print(self.s["computer_won"].format(elapsed))

        # Reset game state for a fresh start
        self.reset_game()

        # go back to leaderboard
        self.screen = Screen.LEADERBOARD
        self._rebuild_leaderboard_lines()

    def _save_debug_log(self, elapsed: float) -> None:
        """Save debug information to a log file for analysis"""
        timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
        log_filename = f"battleship_debug_{timestamp}.log"
        
        with open(log_filename, "w", encoding="utf-8") as f:
            f.write("BATTLESHIP DEBUG LOG\n")
            f.write("=" * 50 + "\n")
            f.write(f"Game ended at: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Game duration: {elapsed:.2f} seconds\n")
            f.write(f"Winner: {self.game.winner}\n\n")
            
            # Computer ships placement
            f.write("COMPUTER SHIPS PLACEMENT:\n")
            f.write("-" * 30 + "\n")
            total_cells = 0
            for ship_key, cells in self.game.computer_ship_cells.items():
                if cells:
                    f.write(f"  {ship_key}: {len(cells)} cells at {sorted(cells)}\n")
                    total_cells += len(cells)
                else:
                    f.write(f"  {ship_key}: NOT PLACED!\n")
            f.write(f"Total ship cells placed: {total_cells} (expected: {self.game.total_ship_cells})\n\n")
            
            # Computer board state
            f.write("COMPUTER BOARD STATE:\n")
            f.write("-" * 25 + "\n")
            for r in range(self.game.n):
                row_str = ""
                for c in range(self.game.n):
                    cell = self.game.computer_board[r][c]
                    if cell is None:
                        row_str += ". "
                    else:
                        row_str += cell[0] + " "  # First letter of ship name
                f.write(f"  Row {r}: {row_str}\n")
            f.write("\n")
            
            # Player shots history
            f.write("PLAYER SHOTS HISTORY:\n")
            f.write("-" * 25 + "\n")
            sorted_shots = sorted(self.game.player_shots_history)
            for i, (row, col) in enumerate(sorted_shots):
                f.write(f"  Shot {i+1}: ({row}, {col})")
                # Check if this shot hit a ship
                if (row, col) in self.computer_view.hits:
                    f.write(" - HIT")
                elif (row, col) in self.computer_view.misses:
                    f.write(" - MISS")
                f.write("\n")
            f.write(f"Total shots: {self.game.player_shots}\n")
            f.write(f"Total hits: {self.game.player_hits}\n")
            f.write(f"Hit ratio: {self.game.player_hits / self.game.player_shots * 100:.1f}%\n\n")
            
            # Computer shots history
            f.write("COMPUTER SHOTS HISTORY:\n")
            f.write("-" * 28 + "\n")
            sorted_computer_shots = sorted(self.game.computer_shots_history)
            for i, (row, col) in enumerate(sorted_computer_shots):
                f.write(f"  Shot {i+1}: ({row}, {col})")
                if (row, col) in self.player_view.hits:
                    f.write(" - HIT")
                elif (row, col) in self.player_view.misses:
                    f.write(" - MISS")
                f.write("\n")
            f.write(f"Total computer shots: {self.game.computer_shots}\n")
            f.write(f"Computer hits: {self.game.computer_hits}\n\n")
            
            # Hit/miss markers on boards
            f.write("HIT/MISS MARKERS:\n")
            f.write("-" * 20 + "\n")
            f.write(f"Player board hits: {len(self.player_view.hits)} at {sorted(self.player_view.hits)}\n")
            f.write(f"Player board misses: {len(self.player_view.misses)} at {sorted(self.player_view.misses)}\n")
            f.write(f"Computer board hits: {len(self.computer_view.hits)} at {sorted(self.computer_view.hits)}\n")
            f.write(f"Computer board misses: {len(self.computer_view.misses)} at {sorted(self.computer_view.misses)}\n\n")
            
            f.write("=" * 50 + "\n")
            f.write("END OF DEBUG LOG\n")
        


    def _record_win(self, time_taken: float) -> None:
        # Ask for player name
        self._show_name_input_dialog(time_taken)

    def _show_name_input_dialog(self, time_taken: float) -> None:
        """Show a simple name input dialog"""
        self.phase = Phase.FINISHED
        
        # Create overlay background
        overlay = shapes.Rectangle(0, 0, self.window.width, self.window.height, color=(0, 0, 0, 150))
        
        # Create dialog box
        dialog_width = 400
        dialog_height = 200
        dialog_x = self.window.width // 2 - dialog_width // 2
        dialog_y = self.window.height // 2 - dialog_height // 2
        
        dialog_bg = shapes.Rectangle(dialog_x, dialog_y, dialog_width, dialog_height, color=(232, 232, 232))
        
        # Create labels
        title = text.Label(
            self.s["congratulations"] + "!",
            font_name="Arial",
            font_size=18,
            x=self.window.width // 2,
            y=dialog_y + dialog_height - 40,
            anchor_x="center",
            anchor_y="center",
            color=TEXT_COLOR,
        )

        prompt = text.Label(
            self.s["enter_name"],
            font_name="Arial",
            font_size=12,
            x=self.window.width // 2,
            y=dialog_y + dialog_height - 80,
            anchor_x="center",
            anchor_y="center",
            color=TEXT_COLOR,
        )
        
        # Store dialog state
        self._dialog_state = {
            "time_taken": time_taken,
            "name": "",
            "overlay": overlay,
            "dialog_bg": dialog_bg,
            "title": title,
            "prompt": prompt,
            "showing": True
        }
        
        # Temporarily override draw to show dialog
        self._original_on_draw = self.on_draw
        self.on_draw = self._draw_name_dialog

    def _draw_name_dialog(self):
        """Draw the name input dialog"""
        self._original_on_draw()
        
        # Draw overlay and dialog
        self._dialog_state["overlay"].draw()
        self._dialog_state["dialog_bg"].draw()
        self._dialog_state["title"].draw()
        self._dialog_state["prompt"].draw()
        
        # Draw current name
        name_text = text.Label(
            self._dialog_state["name"] or "Player",
            font_name="Arial",
            font_size=16,
            x=self.window.width // 2,
            y=self._dialog_state["prompt"].y - 40,
            anchor_x="center",
            anchor_y="center",
            color=(255, 255, 255, 255),
        )
        name_text.draw()
        
        # Draw instructions
        instructions = text.Label(
            self.s["instructions"],
            font_name="Arial",
            font_size=10,
            x=self.window.width // 2,
            y=self._dialog_state["prompt"].y - 80,
            anchor_x="center",
            anchor_y="center",
            color=TEXT_COLOR,
        )
        instructions.draw()

    def _save_name_to_highscore(self, player_name: str) -> None:
        """Save the player name to highscore"""
        if not player_name.strip():
            player_name = "Player"
        
        time_taken = self._dialog_state["time_taken"]
        now = time.strftime("%Y-%m-%d %H:%M")

        players = self.highscore.setdefault("players", [])
        existing = next((p for p in players if p.get("name", "").lower() == player_name.lower()), None)

        if existing:
            existing["wins"] = existing.get("wins", 0) + 1
            existing["best_time"] = min(existing.get("best_time", time_taken), time_taken)
            existing["last_played"] = now
        else:
            players.append({"name": player_name, "wins": 1, "best_time": time_taken, "last_played": now})

        self._save_highscore()
        self._rebuild_leaderboard_lines()
        
        # Hide dialog and restore original draw
        self._dialog_state["showing"] = False
        self.on_draw = self._original_on_draw

    def _cycle_language(self) -> None:
        idx = self.lang_keys.index(self.lang)
        self.lang = self.lang_keys[(idx + 1) % len(self.lang_keys)]
        self._apply_language()

    def _cycle_difficulty(self) -> None:
        self.difficulty = "hard" if self.difficulty == "easy" else "easy"
        difficulty_text = self.s["difficulty_easy"] if self.difficulty == "easy" else self.s["difficulty_hard"]
        self.difficulty_btn.text_value = self.s["change_difficulty"].format(difficulty_text)
        self.difficulty_btn.rebuild()

    def _calculate_button_position(self) -> int:
        """Calculate button Y position based on number of highscore entries to avoid overlap"""
        players = self.highscore.get("players", [])
        num_entries = len(players)
        
        # If 5 or fewer entries, use centered position (looks better)
        if num_entries <= 5:
            return self.window.height // 2
        
        # For more entries, shift buttons down to avoid overlap
        # Header is at window.height - 150
        # Each entry takes 25 pixels
        # Last entry would be at: window.height - 180 - (num_entries - 1) * 25
        # Add some margin (80 pixels) below the last entry
        last_entry_y = self.window.height - 180 - min(num_entries - 1, 9) * 25
        button_y = last_entry_y - 80
        
        # Ensure buttons don't go too low (minimum 150 pixels from bottom for rules text)
        min_button_y = 150
        return max(button_y, min_button_y)

    def reset_game(self) -> None:
        self.game = GameLogic(CFG.board_size)
        self.game.place_computer_ships()
        self.phase = Phase.PLACING
        self.rotation = Rotation.H
        self.selected_ship_index = 0
        self.start_time = None

        # Clear all markers including destroyed cells
        self.player_view.hits.clear()
        self.player_view.misses.clear()
        self.player_view.destroyed_cells.clear()
        self.computer_view.hits.clear()
        self.computer_view.misses.clear()
        self.computer_view.destroyed_cells.clear()

        self._update_status_text()


if __name__ == "__main__":
    app = BattleshipApp()
    pyglet.app.run()
