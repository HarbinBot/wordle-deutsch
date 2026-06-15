#!/usr/bin/env python3
import random
import sys
import os
from datetime import date

# ANSI color codes
GREEN  = "\033[42m\033[30m"
YELLOW = "\033[43m\033[30m"
GRAY   = "\033[100m\033[37m"
RESET  = "\033[0m"
BOLD   = "\033[1m"
DIM    = "\033[2m"

WORDS = [
    "APFEL", "BIRNE", "KIRSC", "MANGO", "OLIVE",
    "TISCH", "STUHL", "LAMPE", "FENST", "BODEN",
    "HERZ", "BRIEF", "BAUME", "WOLKE", "STERN",
    "FEUER", "WASSE", "STEIN", "BLUME", "GRASE",
    "PFERD", "TIGER", "VOGEL", "FISCH", "HUNDE",
    "SCHAF", "ADLER", "FUCHS", "RABEN", "OTTER",
    "MUSIK", "TANZE", "SPIEL", "TRAUM", "NACHT",
    "LICHT", "KRAFT", "GLUCK", "FRIEDE", "FRIED",
    "STADT", "DÖRFE", "BRÜCK", "TURME", "HAFEN",
    "BÄCHE", "BERGE", "TEICH", "INSEL", "WÄLDER",
]

# Exactly 5-letter words only
WORDS = [w for w in WORDS if len(w) == 5]

# Add more proper 5-letter German words
WORDS += [
    "ABEND", "ANGST", "ARBEI", "ACHSE", "AHORN",
    "BAUER", "BLUES", "BRAND", "BREIT", "BRUST",
    "DAMEN", "DANKE", "DICKE", "DRAFT", "DREHE",
    "EBENE", "EIMER", "EINIG", "EISEN", "ENGEL",
    "FAHRT", "FALKE", "FARBE", "FEDER", "FEHLE",
    "GABEL", "GARTE", "GEIST", "GLEIS", "GRENZ",
    "HALTE", "HANDEL", "HARTE", "HAUPT", "HEFTE",
    "IDEEN", "IMAGE", "INNEN", "INPUT", "IRREN",
    "JAGEN", "JAHRE", "JETZT", "JUBEL", "JUDGE",
    "KARTE", "KATZE", "KAFFE", "KETTE", "KLANG",
    "LADEN", "LÄRME", "LAUFE", "LEBEN", "LEHRE",
    "MALER", "MARKT", "MASSE", "MEILE", "MITTE",
    "NADEL", "NAHER", "NATUR", "NEBEL", "NEBEN",
    "OFFEN", "ONKEL", "OPTIK", "ORDER", "ORGEL",
    "PANEL", "PAPIE", "PARKS", "PAUSE", "PEGEL",
    "RADAR", "RATEN", "RAUCH", "REGAL", "REISE",
    "SALZE", "SAUCE", "SEGEL", "SEITE", "SENKE",
    "TAGEN", "TASTE", "TAXEN", "TINTE", "TITEL",
    "ÜBUNG", "UHRZE", "ULTRA", "UNTEN", "URKUN",
    "VAGEN", "VALVE", "VATER", "VITAL", "VOGEL",
    "WAHLE", "WÄCHE", "WALZE", "WELLE", "WINDE",
    "YACHT", "ZEIGE", "ZELTE", "ZIELE", "ZUGES",
]

WORDS = list(set(w for w in WORDS if len(w) == 5))

# Deterministic daily word
def get_daily_word():
    day_index = (date.today() - date(2024, 1, 1)).days
    return WORDS[day_index % len(WORDS)]

def color_guess(guess, target):
    result = []
    target_chars = list(target)
    guess_chars = list(guess)
    colors = [""] * 5

    # First pass: green
    for i in range(5):
        if guess_chars[i] == target_chars[i]:
            colors[i] = GREEN
            target_chars[i] = None

    # Second pass: yellow
    for i in range(5):
        if colors[i]:
            continue
        if guess_chars[i] in target_chars:
            colors[i] = YELLOW
            target_chars[target_chars.index(guess_chars[i])] = None
        else:
            colors[i] = GRAY

    row = ""
    for i in range(5):
        row += f"{colors[i]} {guess_chars[i]} {RESET}"
    return row

def keyboard_display(guesses, target):
    keys = "QWERTZUIOPASDFGHJKLYXCVBNM"
    guessed = {}
    for guess in guesses:
        for i, ch in enumerate(guess):
            if ch == target[i]:
                guessed[ch] = GREEN
            elif ch in target and guessed.get(ch) != GREEN:
                guessed[ch] = YELLOW
            elif ch not in guessed:
                guessed[ch] = GRAY

    rows = ["QWERTZUIOP", "ASDFGHJKLY", "XCVBNM"]
    lines = []
    for row in rows:
        line = " ".join(f"{guessed.get(c, DIM)} {c} {RESET}" for c in row)
        lines.append(line)
    return "\n".join(lines)

def clear():
    os.system("clear")

def print_board(guesses, target, max_guesses=6):
    print(f"\n  {BOLD}🟩 WORDLE auf Deutsch{RESET}\n")
    for i in range(max_guesses):
        if i < len(guesses):
            print("  " + color_guess(guesses[i], target))
        else:
            print(f"  {DIM} _   _   _   _   _ {RESET}")
    print()

def main():
    target = get_daily_word()
    guesses = []
    max_guesses = 6
    won = False

    clear()

    while len(guesses) < max_guesses and not won:
        print_board(guesses, target)
        print(keyboard_display(guesses, target))
        print()

        attempt = len(guesses) + 1
        try:
            raw = input(f"  Versuch {attempt}/{max_guesses}: ").strip().upper()
        except (EOFError, KeyboardInterrupt):
            print("\n  Tschüss! 👋")
            sys.exit(0)

        if len(raw) != 5:
            clear()
            print(f"\n  ⚠️  Bitte genau 5 Buchstaben eingeben.\n")
            continue

        guesses.append(raw)
        clear()

        if raw == target:
            won = True

    print_board(guesses, target)

    if won:
        msgs = ["Genie! 🧠", "Ausgezeichnet! 🌟", "Super! 🎉", "Gut gemacht! 👏", "Schön! 😊", "Puh, gerade noch! 😅"]
        print(f"  {BOLD}{msgs[min(len(guesses)-1, 5)]}{RESET}")
        print(f"  Du hast {len(guesses)}/6 Versuchen gebraucht.\n")
    else:
        print(f"  Schade! Das Wort war: {BOLD}{target}{RESET}\n")

    print("  Komm morgen wieder für ein neues Wort!\n")

if __name__ == "__main__":
    main()
