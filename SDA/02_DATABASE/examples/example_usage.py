"""Ví dụ sử dụng Database System - Local Storage + Import dữ liệu."""

from __future__ import annotations

import json
import tempfile
from pathlib import Path
from typing import Any, Dict, List

from database.constants import ImportFormat, StorageMode
from database.importer import ImportConfig
from database.local_storage import LocalStorage, StorageFilter
from database.manager import DatabaseManager


def run_demo() -> None:
    """Chạy demo Database System."""
    print("=" * 60)
    print("SDA DATABASE SYSTEM - LOCAL STORAGE DEMO")
    print("=" * 60)

    # Dùng thư mục tạm để demo
    with tempfile.TemporaryDirectory() as tmpdir:
        storage = LocalStorage(storage_dir=Path(tmpdir))
        manager = DatabaseManager(storage)

        print(f"\n[1] Storage dir: {storage.storage_dir}")

        # Tạo collection users
        users = storage.collection("users")
        print("[2] Created collection 'users'")

        # Thêm bản ghi
        user1 = users.insert({"id": "u1", "username": "alice", "age": 30})
        user2 = users.insert({"id": "u2", "username": "bob", "age": 25})
        user3 = users.insert({"id": "u3", "username": "carol", "age": 35})
        print(
            f"[3] Inserted: {user1['username']}, {user2['username']}, {user3['username']}"
        )

        # Đọc bản ghi
        fetched = users.get("u1")
        print(f"[4] Fetched u1: {fetched['username']}")

        # Danh sách
        all_users = users.list()
        print(f"[5] List all: {len(all_users)} users")

        # Lọc
        filt = StorageFilter(equals={"age": 30})
        filtered = users.list(filters=filt)
        print(f"[6] Filter age=30: {[u['username'] for u in filtered]}")

        # Cập nhật
        updated = users.update("u2", {"age": 26})
        print(f"[7] Updated u2 age: {updated['age']}")

        # Xóa
        deleted = users.delete("u3")
        print(f"[8] Deleted u3: {deleted}")

        # Đếm
        total = users.count()
        print(f"[9] Total users now: {total}")

        # Tự sinh id khi không cung cấp
        auto = users.insert({"username": "dave", "age": 40})
        print(f"[10] Auto-generated id: {auto['id'][:8]}...")

    # =================================================================
    # PHẦN IMPORT DỮ LIỆU (RÀNG BUỘC CHÍNH CỦA KHO DỮ LIỆU NÀY)
    # =================================================================
    print("\n" + "=" * 60)
    print("SDA DATABASE SYSTEM - IMPORT DATA DEMO")
    print("=" * 60)

    with tempfile.TemporaryDirectory() as tmpdir:
        storage = LocalStorage(storage_dir=Path(tmpdir))
        manager = DatabaseManager(storage)
        workdir = Path(tmpdir)

        # 1. Import từ JSON
        json_path = workdir / "products.json"
        json_path.write_text(
            json.dumps(
                {
                    "data": [
                        {"id": "p1", "name": "Laptop", "price": 1500},
                        {"id": "p2", "name": "Mouse", "price": 25},
                        {"id": "p3", "name": "Keyboard", "price": 80},
                    ]
                }
            ),
            encoding="utf-8",
        )
        result = manager.import_json(
            str(json_path),
            ImportConfig(collection_name="products", mode=StorageMode.APPEND),
        )
        print(f"\n[Import JSON] {result.message}")
        print(f"  -> products count: {manager.count('products')}")

        # 2. Import từ CSV
        csv_path = workdir / "orders.csv"
        csv_path.write_text(
            "order_id,customer,amount\no1,Alice,100\no2,Bob,250\no3,Carol,75\n",
            encoding="utf-8",
        )
        result = manager.import_csv(
            str(csv_path),
            ImportConfig(
                collection_name="orders",
                id_field="order_id",
                mode=StorageMode.APPEND,
            ),
        )
        print(f"\n[Import CSV] {result.message}")
        first_order = manager.get("orders", "o1", id_field="order_id")
        print(f"  -> first order: {first_order}")

        # 3. Import dữ liệu trực tiếp (tự sinh id)
        data = [
            {"name": "User X", "role": "admin"},
            {"name": "User Y", "role": "editor"},
        ]
        result = manager.import_data(data, "temp_users")
        print(f"\n[Import Data] {result.message}")
        print(f"  -> temp_users count: {manager.count('temp_users')}")

        # 4. Import CSV với column mapping
        csv2 = workdir / "mapped.csv"
        csv2.write_text("STT,HoVaTen,NamSinh\n1,Nguyen Van A,1990\n2,Tran Thi B,1995\n", encoding="utf-8")
        result = manager.import_csv(
            str(csv2),
            ImportConfig(
                collection_name="persons",
                column_mapping={"STT": "stt", "HoVaTen": "full_name", "NamSinh": "birth_year"},
                mode=StorageMode.APPEND,
            ),
        )
        print(f"\n[Import CSV Mapping] {result.message}")
        person = manager.get("persons", "1")
        print(f"  -> person: {person}")

        # 5. Thống kê toàn bộ
        stats = manager.get_stats()
        print(f"\n[Stats] total records: {stats['total_records']}")
        print(f"  -> collections: {list(stats['collections'].keys())}")

    print("\n" + "=" * 60)
    print("DATABASE SYSTEM DEMO COMPLETED SUCCESSFULLY")
    print("=" * 60)


if __name__ == "__main__":
    run_demo()
