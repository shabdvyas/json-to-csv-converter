# JSON to CSV Converter

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Convert a JSON file (a list of objects, or a single object) into a CSV file.

## Features
- Converts a JSON list of objects to CSV with a header row
- Preserves column order across all rows
- Handles a single JSON object as a one-row CSV
- Clear errors for empty files, non-object lists, and bad JSON

## How to Run
```bash
python3 json_to_csv_converter.py --demo
python3 json_to_csv_converter.py input.json output.csv
python3 json_to_csv_converter.py
```

## Example output
```
JSON to CSV Converter - demo
  Wrote 2 rows, columns: name, age, city
name,age,city
Shabd,16,Sagwara
Mridul,16,Udaipur
```

## Author
Shabd Vyas
