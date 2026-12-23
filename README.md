# DuckDB, Pandas & Polars

Use the Home Credit Default Risk CSV files to explore the same local data
profiling task in DuckDB, pandas, and Polars. Each pipeline reports row counts
and per-column non-null/null counts, writes a CSV profile under `results/`, and
prints its processing time. No AWS credentials or S3 access are needed.

## Requirements

The project uses Python 3.11 and Poetry. By default, the input is:

`/Users/jaideepsharma/Documents/Projects/1_RISK_DATA_ENGINE/data/raw/application_train.csv`

Install each environment:

```bash
make install FOLDER=duckdb
make install FOLDER=polars
make install FOLDER=pandas
```

Run one implementation:

```bash
make run FOLDER=duckdb
make run FOLDER=polars
make run FOLDER=pandas
```

Or run all three against the same file:

```bash
make benchmark
```

To select another CSV, set `DATA_FILE` to its path:

```bash
make benchmark DATA_FILE="/path/to/another.csv"
```

The three output files are written to `results/` and are named after the input
file and implementation. The printed time covers reading and computing the
profile, but not writing the output CSV. pandas loads the full file into
memory, so use a smaller CSV if available memory is limited.

For fair comparisons, use the same CSV and machine, and run each implementation
more than once. The scripts count empty CSV fields as missing; compare the
profile outputs as well as elapsed time, especially if you change parser
options.
