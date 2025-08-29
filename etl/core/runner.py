# etl/core/runner.py
import os
import yaml
import pandas as pd
from .registry import EXTRACTORS, TRANSFORMS, LOADERS


def run_job(job_path: str):
    with open(job_path, "r", encoding="utf-8") as f:
        job = yaml.safe_load(f)

    # 1) Extract
    src = job["source"]
    extractor = EXTRACTORS[src["type"]]()
    df = extractor.extract(src)

    # 2) Transform (list of ops)
    for step in job.get("transform", []):
        op = step["op"]
        fn = TRANSFORMS.get(op)
        if not fn:
            raise ValueError(f"Unknown transform op: {op}")
        df = fn(df, step)

    # 3) Load
    sink = job["sink"]
    loader = LOADERS[sink["type"]]()
    loader.load(df, sink)

    return df.shape
