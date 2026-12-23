import csv
import os
import time
from pathlib import Path

import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DATA_FILE = Path(
    "/Users/jaideepsharma/Documents/Projects/1_RISK_DATA_ENGINE/data/raw/application_train.csv"
)


def profile_csv(data_file: Path) -> tuple[int, list[tuple[str, int]]]:
    frame = pd.read_csv(data_file, keep_default_na=False, na_values=[""])
    row_count = len(frame)
    column_counts = [
        (column, int(non_null_count))
        for column, non_null_count in frame.notna().sum().items()
    ]
    return row_count, column_counts


def write_profile(
    data_file: Path, engine: str, row_count: int, column_counts: list[tuple[str, int]]
) -> Path:
    results_dir = ROOT_DIR / "results"
    results_dir.mkdir(exist_ok=True)
    output_file = results_dir / f"{data_file.stem}_profile_{engine}.csv"
    with output_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(("column", "row_count", "non_null_count", "null_count"))
        for column, non_null_count in column_counts:
            writer.writerow(
                (column, row_count, non_null_count, row_count - non_null_count)
            )
    return output_file


def main() -> None:
    data_file = Path(os.environ.get("DATA_FILE", str(DEFAULT_DATA_FILE))).expanduser()
    if not data_file.is_file():
        raise FileNotFoundError(f"CSV file not found: {data_file}")

    start_time = time.perf_counter()
    row_count, column_counts = profile_csv(data_file)
    elapsed = time.perf_counter() - start_time
    output_file = write_profile(data_file, "pandas", row_count, column_counts)

    print(
        f"pandas: {row_count:,} rows, {len(column_counts):,} columns, "
        f"{elapsed:.3f} seconds (read + profile)"
    )
    print(f"Profile written to {output_file}")


if __name__ == "__main__":
    main()
