import os
import time
import random
import string
import curses

try:
    from modules import ghost_trace, leak_hunter, honey_trap
except ImportError:
    from modules import ghosttrace as ghost_trace, leakhunter as leak_hunter, honeytrap as honey_trap

BANNER_LINES = [
    r"  ____  _               _               ____                     _ ",
    r" / ___|| |__   __ _  __| | _____      _/ ___|_   _  __ _ _ __ __| |",
    r" \___ \| '_ \ / _` |/ _` |/ _ \ \ /\ / / |  _| | | |/ _` | '__/ _` |",
    r"  ___) | | | | (_| | (_| | (_) \ V  V /| |_| | |_| | (_| | | | (_| |",
    r" |____/|_| |_|\__,_|\__,_|\___/ \_/\_/  \____|\__,_|\__,_|_|  \__,_|",
    r"         Security, Leak & Honeypot Framework | by R3xaul"
]

MENU_ITEMS = ["Ghost Trace", "Leak Hunter", "Honey Trap", "Çıkış"]
MATRIX_CHARS = string.ascii_letters + string.digits + "@#$%&*+=?;:<>~^"

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def get_perimeter_points(top, left, bottom, right):
    points = []
    for x in range(left, right + 1):
        points.append((top, x))
    for y in range(top + 1, bottom + 1):
        points.append((y, right))
    for x in range(right - 1, left - 1, -1):
        points.append((bottom, x))
    for y in range(bottom - 1, top, -1):
        points.append((y, left))
    return points

def glitch_text(line):
    chars = list(line)
    for _ in range(random.randint(4, 10)):
        idx = random.randint(0, len(chars) - 1)
        if chars[idx] != " ":
            if random.random() < 0.55:
                chars[idx] = " "
            else:
                chars[idx] = random.choice(MATRIX_CHARS)
    return "".join(chars)

def draw_menu(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.keypad(True)
    curses.start_color()
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_BLACK, curses.COLOR_GREEN)
    curses.init_pair(3, curses.COLOR_WHITE, curses.COLOR_BLACK)

    selected = 0
    progress = 0.0
    next_glitch_time = time.time() + random.uniform(3.0, 4.0)
    glitch_end_time = 0

    while True:
        stdscr.erase()
        max_y, max_x = stdscr.getmaxyx()

        if max_y < 22 or max_x < 85:
            stdscr.addstr(0, 0, "Lütfen terminal penceresini biraz büyütün!")
            stdscr.refresh()
            time.sleep(0.1)
            continue

        for layer in range(3):
            top = 1 + layer
            left = 2 + layer
            bottom = max_y - 2 - layer
            right = max_x - 3 - layer

            if bottom <= top or right <= left:
                continue

            perimeter = get_perimeter_points(top, left, bottom, right)
            plen = len(perimeter)
            base_head = int(progress * plen)

            for i in range(plen):
                idx = (base_head - i) % plen
                wy, wx = perimeter[idx]
                try:
                    if i == 0:
                        stdscr.addstr(wy, wx, "█", curses.color_pair(3) | curses.A_BOLD)
                    elif i < 10:
                        ch = random.choice(MATRIX_CHARS)
                        stdscr.addstr(wy, wx, ch, curses.color_pair(1) | curses.A_BOLD)
                    else:
                        ch = random.choice(MATRIX_CHARS)
                        stdscr.addstr(wy, wx, ch, curses.color_pair(1))
                except curses.error:
                    pass

        now = time.time()
        if now >= next_glitch_time:
            glitch_end_time = now + 0.25
            next_glitch_time = now + random.uniform(3.0, 4.5)

        is_glitch = now < glitch_end_time
        for idx, line in enumerate(BANNER_LINES):
            if is_glitch and random.random() < 0.75:
                display_line = glitch_text(line)
            else:
                display_line = line
            bx = max(10, (max_x - len(display_line)) // 2)
            stdscr.addstr(6 + idx, bx, display_line, curses.color_pair(1) | curses.A_BOLD)

        row_y = 15
        center_x = max_x // 2
        positions = [
            (row_y, center_x - 25),
            (row_y, center_x - 6),
            (row_y, center_x + 13),
            (row_y + 3, center_x - 4)
        ]

        for i, item in enumerate(MENU_ITEMS):
            iy, ix = positions[i]
            label = f"[ {item} ]"
            if i == selected:
                stdscr.addstr(iy, ix, label, curses.color_pair(2) | curses.A_BOLD)
            else:
                stdscr.addstr(iy, ix, label, curses.color_pair(3))

        status_bar = "[ MODE: STEALTH ]  |  [ HOST: ONLINE ]  |  [ ENGINE: PYTHON 3 ]"
        stdscr.addstr(max_y - 6, max(10, (max_x - len(status_bar)) // 2), status_bar, curses.color_pair(1))

        stdscr.refresh()
        key = stdscr.getch()

        if key == curses.KEY_RIGHT:
            if selected < 2:
                selected += 1
        elif key == curses.KEY_LEFT:
            if selected > 0 and selected <= 2:
                selected -= 1
        elif key == curses.KEY_DOWN:
            selected = 3
        elif key == curses.KEY_UP:
            if selected == 3:
                selected = 1
        elif key in (10, 13):
            return MENU_ITEMS[selected]

        progress = (progress + 0.005) % 1.0
        time.sleep(0.03)

def main():
    while True:
        choice = curses.wrapper(draw_menu)
        clear_screen()

        if choice == "Çıkış":
            print("ShadowGuard kapatıldı.")
            break
        elif choice == "Ghost Trace":
            ghost_trace.run()
        elif choice == "Leak Hunter":
            leak_hunter.run()
        elif choice == "Honey Trap":
            honey_trap.run()

        input("\nAna menüye dönmek için Enter'a basın...")

if __name__ == "__main__":
    main()
