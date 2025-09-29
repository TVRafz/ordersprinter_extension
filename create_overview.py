#!./venv/bin/python

"""
    Ordersprinter extension
    author: Tim Wisotzki
    version: 0.0.1 (pre alpha)
    date: 28.09.2025
"""

import mariadb
import sys
import time

DEBUG = True

# DB config
db_config = {
    'host' : 'localhost',
    'port' : 3306,
    'user' : 'os_',
    'password' : 'dbpass',
    'database' : 'ordersprinter',
}

def file_writer(data):
    html_table="<table>\n"
    for row in data:
        html_table += " <tr>" + "".join(f"<td class='number'>{cell}</td>" for cell in row) + "</tr>\n"
    html_table += "</table>"
    with open("index.html", "w") as f:
        f.write(f"""
<!DOCTYPE html>
<html>
<head>
    <title>Overview</title>
    <meta http-equiv="refresh" content="5">
    <meta charset="UTF-8">
    <style>
        td {{
            font-size: 20px;
        }}
    </style>
</head>
<body>
    {html_table}
<script>
    const numbers = document.querySelectorAll(".number");
    numbers.forEach(el => {{ 
        const value = parseInt(el.textContent);
        if (value > 7) {{
            el.style.color = "red";
            el.style.fontWeight = "bold";
        }} else if (value > 4) {{
            el.style.color = "yellow";
        }}
    }});
</script>
</body>
</html>
        """)

def run_db_operations():
    conn = None
    cursor = None
    try:
        conn = mariadb.connect(**db_config)
        cursor = conn.cursor()
        select_query = """
            SELECT os_products.shortname, count(os_products.shortname) 
            FROM os_queue 
            LEFT JOIN os_products ON os_queue.productid=os_products.id 
            LEFT JOIN os_prodtype ON os_products.category=os_prodtype.id 
            WHERE readytime IS NULL AND kind = 0
            GROUP BY os_products.shortname;
        """

        cursor.execute(select_query)
        file_writer(cursor)
        if DEBUG:
            for row in cursor:
                print(row)
            
    except mariadb.Error as e:
        print(f"Error during DB connection")
        conn.rollback()

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


if __name__=="__main__":
    while True:
        run_db_operations()
        time.sleep(10)
