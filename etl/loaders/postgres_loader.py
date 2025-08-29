# etl/loaders/postgres_loader.py
import pandas as pd
from sqlalchemy import create_engine, text
from ..core.base import Loader
from ..core.registry import register_loader


@register_loader("postgres")
class PostgresLoader(Loader):
    def load(self, df: pd.DataFrame, config: dict) -> None:
        url = config["url"]  # "postgresql+psycopg://user:pass@host:5432/db"
        table = config["table"]
        mode = config.get("mode", "append")  # append|replace|upsert
        pk = config.get("pk", [])            # for upsert

        engine = create_engine(url)
        with engine.begin() as conn:
            if mode == "replace":
                df.head(0).to_sql(table, conn,
                                  if_exists="replace", index=False)
                df.to_sql(table, conn, if_exists="append", index=False)
                return

            if mode == "append":
                df.to_sql(table, conn, if_exists="append", index=False)
                return

            if mode == "upsert":
                # Write to temp table then merge (Postgres)
                temp_table = f"tmp_{table}"
                conn.execute(text(f'DROP TABLE IF EXISTS "{temp_table}"'))
                df.head(0).to_sql(temp_table, conn,
                                  if_exists="replace", index=False)
                df.to_sql(temp_table, conn, if_exists="append", index=False)

                cols = list(df.columns)
                collist = ", ".join([f'"{c}"' for c in cols])
                updates = ", ".join(
                    [f'"{c}" = EXCLUDED."{c}"' for c in cols if c not in pk])
                pklist = ", ".join([f'"{k}"' for k in pk])

                merge_sql = f'''
                INSERT INTO "{table}" ({collist})
                SELECT {collist} FROM "{temp_table}"
                ON CONFLICT ({pklist}) DO UPDATE SET {updates};
                '''
                # Create target table if missing
                conn.execute(text(
                    f'CREATE TABLE IF NOT EXISTS "{table}" (LIKE "{temp_table}" INCLUDING ALL)'))
                conn.execute(text(merge_sql))
                conn.execute(text(f'DROP TABLE IF EXISTS "{temp_table}"'))
                return

            raise ValueError(f"Unknown mode: {mode}")
