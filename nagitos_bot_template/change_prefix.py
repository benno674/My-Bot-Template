import os
import re
import shutil
import sys

FILE = "bot.py"
BACKUP = "bot.original.py"
ORIGINAL_PREFIX = "mods"

if len(sys.argv) != 2:
    print("Usage: python change_prefix.py <new prefix>")
    print("Example: python change_prefix.py hey   (commands become: hey help, hey play ...)")
    sys.exit(1)

new = sys.argv[1].strip().lower()
if not re.fullmatch(r"[a-z0-9]{1,15}", new):
    print("The prefix must be one word with only letters and numbers (max 15), like: hey, nova, bot2")
    sys.exit(1)
if new == ORIGINAL_PREFIX:
    print(f'"{ORIGINAL_PREFIX}" is already the default prefix. Pick a different word.')
    sys.exit(1)

with open(FILE, encoding="utf-8", newline="") as f:
    code = f.read()

match = re.search(r'^BOT_PREFIX = "([a-z0-9]+)"$', code, re.M)
if not match:
    print("Couldn't find the BOT_PREFIX line in bot.py. Is this the right file?")
    sys.exit(1)
current = match.group(1)
if current != ORIGINAL_PREFIX:
    print(f'bot.py already uses the prefix "{current}".')
    print(f"To pick a different one, copy {BACKUP} over {FILE} and run this again")
    print("(that also undoes any other edits you made to bot.py).")
    sys.exit(1)

if not os.path.exists(BACKUP):
    shutil.copyfile(FILE, BACKUP)

pattern = re.compile(r"(?<![\w-])" + ORIGINAL_PREFIX + r"(?=[ `])(?! can set custom)")
code, count = pattern.subn(new, code)
code = code.replace(f'BOT_PREFIX = "{ORIGINAL_PREFIX}"', f'BOT_PREFIX = "{new}"', 1)
code = code.replace(f'ctx.me.name, "{ORIGINAL_PREFIX}",', f'ctx.me.name, "{new}",', 1)

with open(FILE, "w", encoding="utf-8", newline="") as f:
    f.write(code)

print(f'Done! The prefix is now "{new}" ({count} messages updated).')
print(f"Your untouched copy is saved as {BACKUP}.")
print(f"Restart the bot, then try:  {new} help")
