import json
import sys

SLOTS_FILE = "slots.json"


def load_slots():
    try:
        with open(SLOTS_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def main():
    slots = load_slots()
    if len(sys.argv) > 1 and sys.argv[1] == "list":
        for name, value in sorted(slots.items()):
            print(name, value)


if __name__ == "__main__":
    main()
