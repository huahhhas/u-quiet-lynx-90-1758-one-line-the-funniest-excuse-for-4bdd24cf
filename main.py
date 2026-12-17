import os
LINE = "Sorry I'm late — I got here at 8 in my dream, took a bow, and forgot the real me still had a commute."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
if __name__ == "__main__":
    main()
