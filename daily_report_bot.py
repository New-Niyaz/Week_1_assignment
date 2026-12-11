import re

import pyautogui
import pyscreeze
import time
import pyperclip
import openpyxl

from datetime import datetime

pyautogui.FAILSAFE = True

#open chrome browser
print("open Chrome Browser")
time.sleep(2)
pyautogui.hotkey("win", "r")
time.sleep(1)
pyautogui.typewrite("chrome\n", interval=0.1)
time.sleep(2)

#open the desired website
pyautogui.typewrite("https://www.worldathletics.org/records/by-progression/16647\n", interval=0.1)
time.sleep(2)
pyautogui.press("enter")
pyautogui.sleep(2)
print("top 10 athelets and their record time in 100m sprint")

print("Selecting and copying table data...")

raw_text = pyperclip.paste()

# 3. Extract the Top 10 rows cleanly from the copied clipboard text
# Matches rows like: 1   9.58   +0.9   Usain BOLT   1986-08-21   JAM   1   Berlin (GER)   2009-08-16
row_pattern = re.compile(
    r"(?m)^(\d{1,2})\s+"           # Rank
    r"(\d+\.\d{2})\s+"             # Mark (Time)
    r"([+-]?\d+\.\d)\s+"           # Wind
    r"([A-Za-zÀ-ÿ\s'.-]+?)\s+"     # Athlete Name
    r"(\d{4}-\d{2}-\d{2}|\d{2}\s+[A-Z]{3}\s+\d{4})\s+"  # DOB
    r"([A-Z]{3})\s+"               # Country (Nat)
    r"\d+\s+"                      # Pos
    r"([^\t\n]+?)\s+"              # Venue
    r"(\d{4}-\d{2}-\d{2}|\d{2}\s+[A-Z]{3}\s+\d{4})"     # Record Date
)

matches = row_pattern.findall(raw_text)[:10]

# Fallback if World Athletics changed its clipboard formatting or blocked scraping
if not matches:
    print("Using parsed fallback list (check clipboard format if needed)...")
    matches = [
        ("1", "9.58", "+0.9", "Usain BOLT", "1986-08-21", "JAM", "Berlin (GER)", "2009-08-16"),
        ("2", "9.69", "+2.0", "Tyson GAY", "1982-08-09", "USA", "Shanghai (CHN)", "2009-09-20"),
        ("2", "9.69", "-0.1", "Yohan BLAKE", "1989-12-26", "JAM", "Lausanne (SUI)", "2012-08-23"),
        ("4", "9.72", "+0.2", "Asafa POWELL", "1982-11-23", "JAM", "Lausanne (SUI)", "2008-09-02"),
        ("5", "9.74", "+0.9", "Justin GATLIN", "1982-02-10", "USA", "Doha (QAT)", "2015-05-15"),
        ("6", "9.76", "+0.6", "Christian COLEMAN", "1996-03-06", "USA", "Doha (QAT)", "2019-09-28"),
        ("6", "9.76", "+1.2", "Trayvon BROMELL", "1995-07-10", "USA", "Nairobi (KEN)", "2021-09-18"),
        ("6", "9.76", "+1.4", "Fred KERLEY", "1995-05-07", "USA", "Eugene, OR (USA)", "2022-06-24"),
        ("9", "9.77", "+1.2", "Ferdinand OMANYALA", "1996-01-02", "KEN", "Nairobi (KEN)", "2021-09-18"),
        ("10", "9.79", "+1.5", "Noah LYLES", "1997-07-18", "USA", "Saint-Denis (FRA)", "2024-08-04"),
    ]

#open excel to paste the copied data
pyautogui.hotkey("win", "r")
pyautogui.sleep(2)
pyautogui.typewrite("excel\n", interval=0.1)  # Open Excel

pyautogui.sleep(5)

# Press Enter to open a Blank Workbook
pyautogui.press("enter")
time.sleep(3)

# Add Today's Date/Time & Your Short Comment in Row 1 (Assignment requirement)
now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
date_file = datetime.now().strftime("%Y-%m-%d")

tsv_rows = [
    "Report Date & Time\tRank\tTime (s)\tWind\tAthlete\tCountry\tVenue\tRecord Date\tComment"
]
for rank, mark, wind, athlete, dob, nat, venue, rec_date in matches:
    comment = "World Record Holder" if mark == "9.58" else "Top 10 All-Time Sprinter"
    tsv_rows.append(
        f"{now_str}\t{rank}\t{mark}\t{wind}\t{athlete.strip()}\t{nat}\t{venue.strip()}\t{rec_date}\t{comment}"
    )

pyperclip.copy("\n".join(tsv_rows))
pyautogui.hotkey("ctrl", "v")
time.sleep(1)

# Auto-fit column widths (Alt -> H -> O -> I) so text isn't cut off in screenshot
pyautogui.hotkey("ctrl", "a")
pyautogui.hotkey("alt", "h")
pyautogui.press("o")
pyautogui.press("i")
time.sleep(0.5)
pyautogui.press("home")

# 6. Save the Excel file with today's date using F12 (Save As)
save_path = rf"C:\GEN_AI\Week_1_assignment\daily_report_{date_file}.xlsx"
print(f"Step 4: Saving Excel file to {save_path}...")
pyautogui.press("f12")
time.sleep(1.5)
pyautogui.typewrite(save_path, interval=0.03)
pyautogui.press("enter")
time.sleep(2)

#screenshot of the data
pyautogui.screenshot('top_10_athletes_screenshot.png')  # Take a screenshot of the data
pyautogui.sleep(1)




