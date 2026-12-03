import os

NAME = "Left on Seen by My Provisional Score"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(NAME)

if __name__ == "__main__":
    main()
