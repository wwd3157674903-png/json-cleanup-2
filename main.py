import json
import sys


def main() -> None:
    records = json.load(sys.stdin)

    seen = set()
    kept = []
    for record in records:
        record_id = record["id"]
        if record_id not in seen:
            seen.add(record_id)
            kept.append(record)

    kept.sort(key=lambda record: record["id"])
    json.dump(kept, sys.stdout, separators=(",", ":"))


if __name__ == "__main__":
    main()