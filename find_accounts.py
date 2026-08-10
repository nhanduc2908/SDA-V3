from pathlib import Path
import json
import sqlite3
import csv
import re
import sys


# ============================================================
# CONFIG
# ============================================================

ROOT = Path(r"F:\SOCV3\SDA")

MAX_TEXT_FILE_SIZE = 20 * 1024 * 1024

ACCOUNT_KEYWORDS = {
    "username",
    "user_name",
    "userid",
    "user_id",
    "email",
    "password",
    "password_hash",
    "passwd",
    "role",
    "roles",
    "account",
    "accounts",
    "credential",
    "credentials",
    "auth",
    "authentication",
}

DB_EXTENSIONS = {
    ".db",
    ".sqlite",
    ".sqlite3",
}

TEXT_EXTENSIONS = {
    ".json",
    ".csv",
    ".txt",
    ".yaml",
    ".yml",
    ".toml",
    ".env",
    ".ini",
    ".conf",
}


# ============================================================
# CONSOLE
# ============================================================

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


# ============================================================
# RESULT
# ============================================================

results = []


def add_result(
    path,
    category,
    detail,
):
    results.append(
        {
            "path": str(path),
            "category": category,
            "detail": detail,
        }
    )


# ============================================================
# SQLITE
# ============================================================

def scan_sqlite(path: Path):

    try:

        conn = sqlite3.connect(
            f"file:{path}?mode=ro",
            uri=True,
            timeout=1,
        )

        cursor = conn.cursor()

        tables = cursor.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            ORDER BY name
            """
        ).fetchall()

        for row in tables:

            table = row[0]

            try:

                columns = cursor.execute(
                    f"PRAGMA table_info([{table}])"
                ).fetchall()

            except Exception:
                continue

            column_names = [
                str(column[1])
                for column in columns
            ]

            account_columns = [
                column
                for column in column_names
                if column.lower()
                in ACCOUNT_KEYWORDS
            ]

            table_name_match = any(
                keyword in table.lower()
                for keyword in [
                    "user",
                    "account",
                    "auth",
                    "credential",
                    "login",
                    "role",
                ]
            )

            if account_columns or table_name_match:

                detail = (
                    f"table={table}; "
                    f"columns={', '.join(column_names)}"
                )

                add_result(
                    path,
                    "SQLITE ACCOUNT TABLE",
                    detail,
                )

        conn.close()

    except Exception:
        pass


# ============================================================
# JSON
# ============================================================

def scan_json(path: Path):

    try:

        if path.stat().st_size > MAX_TEXT_FILE_SIZE:
            return

        with path.open(
            "r",
            encoding="utf-8",
            errors="ignore",
        ) as file:

            data = json.load(file)

        found = set()

        def recursive_scan(value):

            if isinstance(value, dict):

                for key, val in value.items():

                    key_lower = str(key).lower()

                    if key_lower in ACCOUNT_KEYWORDS:

                        found.add(key_lower)

                    recursive_scan(val)

            elif isinstance(value, list):

                for item in value:
                    recursive_scan(item)

        recursive_scan(data)

        if found:

            add_result(
                path,
                "JSON ACCOUNT DATA",
                "keys=" + ", ".join(sorted(found)),
            )

    except Exception:
        pass


# ============================================================
# CSV
# ============================================================

def scan_csv(path: Path):

    try:

        if path.stat().st_size > MAX_TEXT_FILE_SIZE:
            return

        with path.open(
            "r",
            encoding="utf-8-sig",
            errors="ignore",
            newline="",
        ) as file:

            reader = csv.reader(file)

            header = next(
                reader,
                [],
            )

        found = [
            column
            for column in header
            if str(column).lower()
            in ACCOUNT_KEYWORDS
        ]

        if found:

            add_result(
                path,
                "CSV ACCOUNT DATA",
                "columns=" + ", ".join(found),
            )

    except Exception:
        pass


# ============================================================
# TEXT / CONFIG
# ============================================================

def scan_text(path: Path):

    try:

        if path.stat().st_size > MAX_TEXT_FILE_SIZE:
            return

        text = path.read_text(
            encoding="utf-8",
            errors="ignore",
        )

        lower = text.lower()

        found = []

        for keyword in ACCOUNT_KEYWORDS:

            pattern = rf"\b{re.escape(keyword)}\b"

            if re.search(pattern, lower):

                found.append(keyword)

        if found:

            # Không in nội dung file.
            add_result(
                path,
                "TEXT/CONFIG ACCOUNT REFERENCE",
                "keywords=" + ", ".join(
                    sorted(found)
                ),
            )

    except Exception:
        pass


# ============================================================
# SCAN
# ============================================================

def scan():

    print()
    print("=" * 100)
    print("                 SDA ACCOUNT STORAGE SCANNER")
    print("=" * 100)

    print(
        f"[ROOT] {ROOT}"
    )

    if not ROOT.is_dir():

        print(
            "[FAIL] Không tồn tại SDA ROOT."
        )

        return 1

    files = list(
        ROOT.rglob("*")
    )

    print(
        f"[INFO] Files found: {len(files)}"
    )

    print()
    print(
        "[SCAN] Đang tìm nơi lưu account..."
    )

    for path in files:

        if not path.is_file():
            continue

        suffix = path.suffix.lower()

        if suffix in DB_EXTENSIONS:

            scan_sqlite(path)

        elif suffix == ".json":

            scan_json(path)

        elif suffix == ".csv":

            scan_csv(path)

        elif suffix in TEXT_EXTENSIONS:

            scan_text(path)

    return 0


# ============================================================
# PRINT
# ============================================================

def print_results():

    print()
    print("=" * 100)
    print("ACCOUNT STORAGE FOUND")
    print("=" * 100)

    if not results:

        print(
            "[NOT FOUND] Chưa phát hiện nơi lưu account."
        )

        return

    headers = [
        "TYPE",
        "PATH",
        "DETAIL",
    ]

    rows = [
        [
            item["category"],
            item["path"],
            item["detail"],
        ]
        for item in results
    ]

    widths = []

    for i, header in enumerate(headers):

        width = len(header)

        for row in rows:

            width = max(
                width,
                len(str(row[i])),
            )

        widths.append(
            min(width, 100)
        )

    line = (
        "+"
        + "+".join(
            "-" * (width + 2)
            for width in widths
        )
        + "+"
    )

    print(line)

    print(
        "| "
        + " | ".join(
            headers[i].ljust(widths[i])
            for i in range(len(headers))
        )
        + " |"
    )

    print(line)

    for row in rows:

        display = []

        for i, value in enumerate(row):

            text = str(value)

            if len(text) > 100:

                text = text[:97] + "..."

            display.append(
                text.ljust(widths[i])
            )

        print(
            "| "
            + " | ".join(display)
            + " |"
        )

    print(line)


# ============================================================
# SUMMARY
# ============================================================

def summary():

    print()
    print("=" * 100)
    print("SUMMARY")
    print("=" * 100)

    categories = {}

    for item in results:

        category = item["category"]

        categories[category] = (
            categories.get(category, 0)
            + 1
        )

    print(
        f"Account references found: "
        f"{len(results)}"
    )

    for category, count in sorted(
        categories.items()
    ):

        print(
            f"  {category:<35} : {count}"
        )

    # --------------------------------------------------------
    # ƯU TIÊN DATABASE
    # --------------------------------------------------------

    database_results = [
        item
        for item in results
        if item["category"]
        == "SQLITE ACCOUNT TABLE"
    ]

    print()

    if database_results:

        print(
            "[PRIMARY] Có database/table "
            "có khả năng là nơi lưu account:"
        )

        for item in database_results:

            print(
                f"  -> {item['path']}"
            )

            print(
                f"     {item['detail']}"
            )

    else:

        print(
            "[INFO] Không tìm thấy SQLite "
            "account table."
        )


# ============================================================
# MAIN
# ============================================================

def main():

    code = scan()

    if code != 0:
        return code

    print_results()

    summary()

    print()
    print("=" * 100)
    print("DONE")
    print("=" * 100)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())