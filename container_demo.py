"""Run the fictional store-week without requiring host files or a database server."""
from contextlib import closing
from datetime import date
from importlib import import_module
from pathlib import Path
from tempfile import TemporaryDirectory

from scheduler.__main__ import main as schedule


def main():
    """Import the bundled sample into a temporary database and display a schedule."""
    importer = import_module("import.hr_import")
    sample = Path(__file__).resolve().parent / "import" / "hr_export_clean.csv"
    monday = date(2026, 12, 7)
    with TemporaryDirectory(prefix="shiftsync-demo-") as temporary:
        database = Path(temporary) / "demo.db"
        with closing(importer.connect(database)) as connection:
            importer.init_db(connection)
            result = importer.run_import(connection, sample, today=monday)
        if result["status"] != "SUCCESS" or result["rows_loaded"] != 60:
            raise RuntimeError(f"Sample import failed: {result}")
        print("Fictional demonstration: 60 HR records imported into a temporary database.")
        return schedule(["--db", str(database), "--store", "Downtown Pharmacy",
                         "--week", monday.isoformat(), "--demo"])


if __name__ == "__main__":
    raise SystemExit(main())
