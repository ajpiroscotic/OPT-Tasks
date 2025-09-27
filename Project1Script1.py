
# Script one without Pandas


import csv
import math
from collections import defaultdict, Counter

def is_float(value):
    try:
        float(value)
        return True
    except:
        return False

def compute_stats(values):
    n = len(values)
    if n == 0:
        return None
    values = list(map(float, values))
    mean = sum(values) / n
    min_val, max_val = min(values), max(values)
    variance = sum((x - mean) ** 2 for x in values) / n
    std_dev = math.sqrt(variance)
    return {
        "count": n,
        "mean": mean,
        "min": min_val,
        "max": max_val,
        "std_dev": std_dev
    }

def analyze_file(filename):
    with open(filename, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        data = list(reader)

    columns = reader.fieldnames
    results = {}

    for col in columns:
        col_values = [row[col] for row in data if row[col] != ""]
        if all(is_float(v) for v in col_values):
            results[col] = compute_stats(col_values)
        else:
            counter = Counter(col_values)
            results[col] = {
                "unique_count": len(counter),
                "most_common": counter.most_common(5)
            }
    return results

if __name__ == "__main__":
    filename = "ads.csv"
    stats = analyze_file(filename)
    for col, res in stats.items():
        print(f"\nColumn: {col}\nStats: {res}")
