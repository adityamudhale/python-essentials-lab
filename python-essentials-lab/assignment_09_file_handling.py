# Assignment 9 - File reading (CO5)
from pathlib import Path

try:
    with open(Path(__file__).with_name("data.txt"), "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("File not found")
