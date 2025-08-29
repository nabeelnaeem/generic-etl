# Force imports so decorators run and register components
from .extractors import csv_extractor, jsonl_extractor, excel_extractor, parquet_extractor, db_extractor
from .transformers import basic_ops
from .loaders import file_loader, postgres_loader
