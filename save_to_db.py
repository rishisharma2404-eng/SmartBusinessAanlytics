from db import get_connection


def save_dataframe(df):

    conn = get_connection()
    cursor = conn.cursor()

    for _, row in df.iterrows():

        cursor.execute(
            """
            INSERT INTO BusinessData
            (
                Product_Name,
                Category,
                Quantity,
                Price,
                Sales
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            str(row.get("Product_Name", "")),
            str(row.get("Category", "")),
            int(row.get("Quantity", 0)),
            float(row.get("Price", 0)),
            float(row.get("Sales", 0))
        )

    conn.commit()
    conn.close()