import json
import sys


def export(slots, path):
    with open(path, "w") as f:
        json.dump(slots, f, indent=2)


if __name__ == "__main__":
    export({}, sys.argv[1] if len(sys.argv) > 1 else "scores.json")
