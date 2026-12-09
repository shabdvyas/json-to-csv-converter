"""JSON to CSV Converter - convert a JSON file (list of objects) to CSV.
Usage:
    python3 json_to_csv_converter.py --demo
    python3 json_to_csv_converter.py input.json output.csv
    python3 json_to_csv_converter.py          # interactive mode
"""
import csv, json, sys
from pathlib import Path

def convert_file(input_path, output_path):
    data = json.loads(Path(input_path).read_text(encoding="utf-8"))
    if isinstance(data, dict):
        # A single object becomes one row; a dict of lists becomes rows by key.
        data = [data]
    if not isinstance(data, list) or not data:
        raise ValueError("JSON must be a non-empty list of objects (or a single object)")
    if not all(isinstance(row, dict) for row in data):
        raise ValueError("JSON list items must all be objects")
    fieldnames = []
    for row in data:
        for key in row:
            if key not in fieldnames:
                fieldnames.append(key)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    return len(data), fieldnames

def demo():
    sample = [{"name": "Shabd", "age": 16, "city": "Sagwara"}, {"name": "Mridul", "age": 16, "city": "Udaipur"}]
    Path("demo.json").write_text(json.dumps(sample, indent=2), encoding="utf-8")
    rows, fields = convert_file("demo.json", "demo.csv")
    print("JSON to CSV Converter - demo")
    print(f"  Wrote {rows} rows, columns: {', '.join(fields)}")
    print(Path("demo.csv").read_text(encoding="utf-8").strip())

def interactive():
    print("JSON to CSV Converter")
    try:
        src = input("Input JSON file: ").strip()
        dst = input("Output CSV file: ").strip() or "output.csv"
        rows, fields = convert_file(src, dst)
        print(f"Done: {rows} rows written to {dst} (columns: {', '.join(fields)})")
    except Exception as e:
        print(f"Error: {e}")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--demo" in argv:
        demo(); return 0
    if len(argv) == 2:
        try:
            rows, fields = convert_file(argv[0], argv[1])
            print(f"Done: {rows} rows written to {argv[1]} (columns: {', '.join(fields)})"); return 0
        except Exception as e:
            print(f"Error: {e}"); return 1
    if len(argv) == 1 and argv[0] in ("-h", "--help"):
        print(__doc__); return 0
    interactive(); return 0

if __name__ == "__main__":
    raise SystemExit(main())
