#!/usr/bin/env python3
"""
Git Workshop — Interactive Exercise Runner

A cross-platform CLI/TUI for browsing and setting up git exercises.

Usage:
    python workshop.py              # Interactive menu
    python workshop.py --list       # List all exercises
    python workshop.py <number>     # Set up exercise by number (e.g. python workshop.py 3)
"""

import os
import sys
import subprocess
import shutil
import importlib.util
import platform

# ─── Constants ───────────────────────────────────────────────────────────────

EXERCISES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exercises")

PARTS = [
    "Creating Snapshots",
    "Browsing History",
    "Branching & Merging",
    "Collaboration",
    "Rewriting History",
]

PART_RANGES = {
    "Creating Snapshots": (1, 5),
    "Browsing History": (6, 9),
    "Branching & Merging": (10, 16),
    "Collaboration": (17, 19),
    "Rewriting History": (20, 24),
}

# ─── ANSI Colors ─────────────────────────────────────────────────────────────

BOLD = "\033[1m"
DIM = "\033[2m"
RESET = "\033[0m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
WHITE = "\033[37m"
BG_CYAN = "\033[46m"
BG_DEFAULT = "\033[49m"
CLEAR_LINE = "\033[2K"

# ─── Enable ANSI on Windows ─────────────────────────────────────────────────

def enable_ansi_windows():
    if platform.system() == "Windows":
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
        except Exception:
            pass

# ─── Cross-platform key reading ─────────────────────────────────────────────

def get_key():
    """Read a single keypress. Returns special strings for arrow keys."""
    if platform.system() == "Windows":
        import msvcrt
        key = msvcrt.getch()
        if key in (b"\x00", b"\xe0"):
            key2 = msvcrt.getch()
            if key2 == b"H":
                return "up"
            elif key2 == b"P":
                return "down"
            elif key2 == b"K":
                return "left"
            elif key2 == b"M":
                return "right"
            return None
        if key == b"\r":
            return "enter"
        if key == b"\x1b":
            return "esc"
        if key == b"q":
            return "q"
        if key == b"j":
            return "down"
        if key == b"k":
            return "up"
        try:
            return key.decode("utf-8")
        except Exception:
            return None
    else:
        import tty
        import termios
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
            if ch == "\x1b":
                ch2 = sys.stdin.read(1)
                if ch2 == "[":
                    ch3 = sys.stdin.read(1)
                    if ch3 == "A":
                        return "up"
                    elif ch3 == "B":
                        return "down"
                    elif ch3 == "C":
                        return "right"
                    elif ch3 == "D":
                        return "left"
                return "esc"
            if ch in ("\r", "\n"):
                return "enter"
            if ch == "q":
                return "q"
            if ch == "j":
                return "down"
            if ch == "k":
                return "up"
            if ch == "\x03":
                return "ctrl-c"
            return ch
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

# ─── Exercise discovery ──────────────────────────────────────────────────────

def discover_exercises():
    """Find all exercise directories and return sorted list of (number, id, title)."""
    exercises = []
    if not os.path.isdir(EXERCISES_DIR):
        return exercises
    for name in sorted(os.listdir(EXERCISES_DIR)):
        path = os.path.join(EXERCISES_DIR, name)
        if not os.path.isdir(path):
            continue
        parts = name.split("-", 1)
        if len(parts) != 2 or not parts[0].isdigit():
            continue
        num = int(parts[0])
        # Read title from README first line (after #)
        readme = os.path.join(path, "README.md")
        title = parts[1].replace("-", " ").title()
        if os.path.isfile(readme):
            with open(readme, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("# "):
                        title = line[2:].strip()
                        break
        exercises.append((num, name, title, path))
    return exercises

def get_part_for_exercise(num):
    """Return the part name for a given exercise number."""
    for part, (lo, hi) in PART_RANGES.items():
        if lo <= num <= hi:
            return part
    return "Other"

# ─── Exercise setup ──────────────────────────────────────────────────────────

def setup_exercise(exercise_path, exercise_name):
    """Run the setup.py for an exercise."""
    setup_file = os.path.join(exercise_path, "setup.py")
    if not os.path.isfile(setup_file):
        print(f"\n{YELLOW}No setup.py found for this exercise.{RESET}")
        print(f"Navigate to: {exercise_path}")
        return False

    # Clean previous exercise directory
    exercise_dir = os.path.join(exercise_path, "exercise")
    if os.path.exists(exercise_dir):
        shutil.rmtree(exercise_dir)

    print(f"\n{CYAN}Setting up exercise...{RESET}\n")
    result = subprocess.run(
        [sys.executable, setup_file],
        cwd=exercise_path,
    )
    if result.returncode != 0:
        print(f"\n{YELLOW}Setup finished with errors.{RESET}")
        return False
    return True

def show_readme(exercise_path):
    """Display the exercise README."""
    readme = os.path.join(exercise_path, "README.md")
    if not os.path.isfile(readme):
        return
    with open(readme, "r", encoding="utf-8") as f:
        content = f.read()
    print(f"\n{BOLD}{'─' * 60}{RESET}\n")
    print(content)
    print(f"\n{BOLD}{'─' * 60}{RESET}")

# ─── Terminal helpers ────────────────────────────────────────────────────────

def clear_screen():
    os.system("cls" if platform.system() == "Windows" else "clear")

def hide_cursor():
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

def show_cursor():
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()

def get_terminal_height():
    try:
        return os.get_terminal_size().lines
    except Exception:
        return 24

# ─── Interactive menu ────────────────────────────────────────────────────────

def draw_menu(exercises, selected, scroll_offset):
    """Draw the interactive menu."""
    clear_screen()
    term_height = get_terminal_height()
    header_lines = 4
    footer_lines = 3
    max_visible = term_height - header_lines - footer_lines

    print(f"{BOLD}{CYAN}  Git Workshop{RESET}")
    print(f"  {DIM}Interactive Exercise Runner{RESET}")
    print(f"  {DIM}{'─' * 50}{RESET}")
    print()

    current_part = None
    visible_items = []  # (index_in_exercises, is_header, text)

    for i, (num, name, title, path) in enumerate(exercises):
        part = get_part_for_exercise(num)
        if part != current_part:
            current_part = part
            visible_items.append((None, True, part))
        visible_items.append((i, False, f"{num:02d}. {title}"))

    # Ensure selected item is visible
    # Find position of selected item in visible_items
    selected_vis_idx = 0
    for vi, (ei, is_header, _) in enumerate(visible_items):
        if ei == selected:
            selected_vis_idx = vi
            break

    if selected_vis_idx < scroll_offset:
        scroll_offset = selected_vis_idx
    if selected_vis_idx >= scroll_offset + max_visible:
        scroll_offset = selected_vis_idx - max_visible + 1

    # Don't start mid-list
    if scroll_offset < 0:
        scroll_offset = 0

    end = min(scroll_offset + max_visible, len(visible_items))
    for vi in range(scroll_offset, end):
        ei, is_header, text = visible_items[vi]
        if is_header:
            print(f"  {BOLD}{YELLOW}  {text}{RESET}")
        else:
            if ei == selected:
                print(f"  {BG_CYAN}{BOLD} ▸ {text} {RESET}")
            else:
                print(f"    {text}")

    print()
    print(f"  {DIM}↑/↓ navigate  •  Enter select  •  q quit{RESET}")

    return scroll_offset

def interactive_menu():
    """Run the interactive exercise selector."""
    exercises = discover_exercises()
    if not exercises:
        print("No exercises found!")
        return

    selected = 0
    scroll_offset = 0
    hide_cursor()

    try:
        scroll_offset = draw_menu(exercises, selected, scroll_offset)

        while True:
            key = get_key()
            if key == "ctrl-c" or key == "q" or key == "esc":
                break
            elif key == "up":
                if selected > 0:
                    selected -= 1
                scroll_offset = draw_menu(exercises, selected, scroll_offset)
            elif key == "down":
                if selected < len(exercises) - 1:
                    selected += 1
                scroll_offset = draw_menu(exercises, selected, scroll_offset)
            elif key == "enter":
                num, name, title, path = exercises[selected]
                show_cursor()
                clear_screen()
                print(f"{BOLD}{CYAN}Exercise {num:02d}: {title}{RESET}")
                success = setup_exercise(path, name)
                if success:
                    show_readme(path)
                    exercise_dir = os.path.join(path, "exercise")
                    if os.path.isdir(exercise_dir):
                        print(f"\n{GREEN}{BOLD}Ready!{RESET} Navigate to the exercise directory:")
                        print(f"  {BOLD}cd {exercise_dir}{RESET}\n")
                    else:
                        print(f"\n{GREEN}{BOLD}Ready!{RESET} Follow the instructions above.\n")
                print(f"{DIM}Press any key to return to the menu...{RESET}")
                hide_cursor()
                get_key()
                scroll_offset = draw_menu(exercises, selected, scroll_offset)
    finally:
        show_cursor()
        clear_screen()

# ─── CLI mode ────────────────────────────────────────────────────────────────

def list_exercises():
    """Print all exercises."""
    exercises = discover_exercises()
    current_part = None
    for num, name, title, path in exercises:
        part = get_part_for_exercise(num)
        if part != current_part:
            current_part = part
            print(f"\n{BOLD}{part}{RESET}")
        has_setup = os.path.isfile(os.path.join(path, "setup.py"))
        marker = f"{GREEN}●{RESET}" if has_setup else f"{DIM}○{RESET}"
        print(f"  {marker} {num:02d}. {title}")
    print(f"\n{DIM}● = has setup script  ○ = manual exercise{RESET}\n")

def run_exercise(num):
    """Set up and show a specific exercise by number."""
    exercises = discover_exercises()
    for ex_num, name, title, path in exercises:
        if ex_num == num:
            print(f"{BOLD}{CYAN}Exercise {num:02d}: {title}{RESET}")
            success = setup_exercise(path, name)
            if success:
                show_readme(path)
                exercise_dir = os.path.join(path, "exercise")
                if os.path.isdir(exercise_dir):
                    print(f"\n{GREEN}{BOLD}Ready!{RESET} Navigate to the exercise directory:")
                    print(f"  {BOLD}cd {exercise_dir}{RESET}\n")
            return
    print(f"Exercise {num} not found.")

# ─── Main ────────────────────────────────────────────────────────────────────

def main():
    enable_ansi_windows()

    if len(sys.argv) > 1:
        arg = sys.argv[1]
        if arg in ("--list", "-l", "list"):
            list_exercises()
        elif arg in ("--help", "-h", "help"):
            print(__doc__)
        elif arg.isdigit():
            run_exercise(int(arg))
        else:
            print(f"Unknown argument: {arg}")
            print(__doc__)
    else:
        interactive_menu()

if __name__ == "__main__":
    main()
