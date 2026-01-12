import csv
import math
from dataclasses import dataclass
from pathlib import Path
from typing import List, Tuple

@dataclass
class CSVDataSet:
    values: List[float]
    skipped: int
    source: str


    @classmethod
    def from_csv(cls, file_path: str) -> "CSVDataSet":
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError("File note found: {file_path}")
        
        values: List[float] = []
        skipped = 0

        with path.open(newline="", encoding="utf-8") as f:
            reader = csv.reader(f)

            for row in reader:
                if not row:
                    continue   #Empty row

                for cell in row:
                    cell = cell.strip()
                    if cell == "":
                        continue     #Blank cell

                    cleaned = cell.replace(",", "")

                    try:
                        x = float(cleaned)

                        if not math.isfinite(x):
                            skipped += 1
                            continue

                        values.append(x)

                    except ValueError:
                        skipped += 1


        if not values:
            raise ValueError("No valid numeric values found in the csv file.")

        return cls(values=values, skipped=skipped, source=str(path))


