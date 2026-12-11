# Restart Required to Update: The Honest One-Line Popup.
#
# The entry is one line of at most 199 characters: the brutally honest
# "Restart Required to Install Updates" popup that pops up mid-work.
# The program writes that line to /output/entry.txt.
#
# Draft one used the usual angle (deadline, 40 unsaved tabs, two
# identical buttons). The final line takes the popup's real crime:
# stealing keyboard focus, so the Enter meant for an email becomes the
# restart. The 40 unsaved tabs stay as the stakes, and the closer
# ("The update moves one icon.") is the honest part no real popup
# would ever admit, saved for the final words before the lone [OK].

import os

LINE = ("Restart required: this popup just stole focus, so the Enter "
        "you meant for your email will now restart the machine, 40 "
        "unsaved tabs open. The update moves one icon. [OK]")

assert 1 <= len(LINE) <= 199, len(LINE)
assert LINE.strip() == LINE and "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
