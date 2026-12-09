
import re
import pymysql
from openpyxl import load_workbook

# 1. Excel workbook
file_path = "data/X_Sales.xlsx"

workbook = load_workbook(
    file_path,
    read_only=True,
    data_only=True
)

# 2. MySQL connection
connection = pymysql.connect(
    host="localhost",
    port=3306,
    user="root",
    password="MyPassword123!",
    database="data_analysis",
    charset="utf8mb4"
)

def clean_name(name):
    name = str(name).strip().lower()
    name = re.sub(r"[^a-zA-Z0-9_]", "_", name)
    name = re.sub(r"_+", "_", name).strip("_")
    return name

try:
    with connection.cursor() as cursor:

        for sheet in workbook.worksheets:

            print(f"\nProcessing: {sheet.title}")

            # 3. Get headers
            rows = sheet.iter_rows(values_only=True)
            headers = next(rows, None)

            if not headers:
                print("Empty sheet, skipped.")
                continue

            columns = [clean_name(h) for h in headers]

            # Validate headers
            if any(not col for col in columns):
                raise ValueError(f"Empty column name in {sheet.title}")

            if len(columns) != len(set(columns)):
                raise ValueError(f"Duplicate column names in {sheet.title}")

            table_name = clean_name(sheet.title)

            # 4. Create MySQL table
            column_definitions = ", ".join(
                f"`{col}` TEXT"
                for col in columns
            )

            cursor.execute(
                f"DROP TABLE IF EXISTS `{table_name}`"
            )

            cursor.execute(
                f"""
                CREATE TABLE `{table_name}` (
                    {column_definitions}
                )
                """
            )

            # 5. Insert data in batches
            placeholders = ", ".join(["%s"] * len(columns))

            column_names = ", ".join(
                f"`{col}`" for col in columns
            )

            insert_query = f"""
                INSERT INTO `{table_name}` ({column_names})
                VALUES ({placeholders})
            """

            batch = []
            total_rows = 0

            for row in rows:

                if all(value is None for value in row):
                    continue

                batch.append(tuple(row))

                if len(batch) == 500:
                    cursor.executemany(insert_query, batch)
                    total_rows += len(batch)
                    batch.clear()

            if batch:
                cursor.executemany(insert_query, batch)
                total_rows += len(batch)

            connection.commit()

            print(f"Table: {table_name}")
            print(f"Imported rows: {total_rows}")

    print("\nAll worksheets imported successfully!")

finally:
    connection.close()
    workbook.close()
