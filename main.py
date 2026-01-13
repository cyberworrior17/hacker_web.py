import curses
import random
import time

PASSWORD = "virus123"
CHARS = "01#$%&@*"

TEXT = [
    "WELCOME MR.VIRUS",
    "YOUR INSTAGRAM SECURED @uknown_virus138",
    "",
    "[+] Initializing RED MATRIX protocol...",
    "[+] Loading exploit modules...",
    "[+] Scanning target network...",
    "[+] Firewall bypass successful",
    "[+] Injecting payload...",
    "[+] Establishing secure tunnel...",
    "[+] Accessing system files...",
    "[+] Dumping credentials...",
    "",
    ">>> SYSTEM BREACHED <<<",
    "",
    "CODED BY : MR.VIRUS",
    "MODE     : RED HACKER",
]

def matrix_rain(stdscr, drops):
    h, w = stdscr.getmaxyx()
    for i in range(len(drops)):
        char = random.choice(CHARS)
        y = drops[i]
        if y < h - 1:
            try:
                stdscr.addstr(y, i, char)
            except:
                pass
        drops[i] = y + 1 if random.random() > 0.04 else 0

def typing(stdscr, y, x, text):
    for c in text:
        try:
            stdscr.addstr(y, x, c)
        except:
            pass
        stdscr.refresh()
        time.sleep(0.03)

def password_screen(stdscr):
    curses.echo()
    stdscr.clear()
    h, w = stdscr.getmaxyx()

    stdscr.addstr(h//2 - 1, w//2 - 10, "ENTER PASSWORD:")
    stdscr.refresh()

    pw = stdscr.getstr(h//2, w//2 - 10, 20).decode("utf-8")
    curses.noecho()

    if pw == PASSWORD:
        return True
    else:
        stdscr.clear()
        stdscr.addstr(h//2, w//2 - 7, "ACCESS DENIED")
        stdscr.refresh()
        time.sleep(2)
        return False

def main(stdscr):
    curses.curs_set(0)
    curses.start_color()
    curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)
    stdscr.attron(curses.color_pair(1))

    if not password_screen(stdscr):
        return

    h, w = stdscr.getmaxyx()
    drops = [random.randint(0, h) for _ in range(w)]

    while True:
        stdscr.clear()
        matrix_rain(stdscr, drops)

        y = 2
        for line in TEXT:
            if y >= h - 2:
                break
            typing(stdscr, y, 4, line)
            y += 1
            time.sleep(0.2)

        time.sleep(1)

if __name__ == "__main__":
    curses.wrapper(main)
