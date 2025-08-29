# etl/cli.py
import argparse
from loguru import logger
from .core.runner import run_job


def main():
    parser = argparse.ArgumentParser(description="Run a YAML-defined ETL job.")
    parser.add_argument("job", help="Path to YAML job file")
    args = parser.parse_args()

    logger.info(f"Running job: {args.job}")
    rows, cols = run_job(args.job)
    logger.success(f"Done. Rows={rows}, Cols={cols}")


if __name__ == "__main__":
    main()
