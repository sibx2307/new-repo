from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import pandas as pd
import sqlite3

app = FastAPI()

DB_NAME = "birthday.db"
EXCEL_FILE = "birthdays_sample.xlsx"


# -------------------------------
# API 1: Load Excel into SQLite
# -------------------------------
@app.get("/load-data")
def load_data():

    df = pd.read_excel(EXCEL_FILE)

    conn = sqlite3.connect(DB_NAME)
    df.to_sql("birthdays", conn, if_exists="replace", index=False)
    conn.close()

    return {"message": "Excel data saved to SQLite successfully!"}


# -------------------------------
# API 2: Get Data from DB
# -------------------------------
@app.get("/get")
def get_data():

    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql("SELECT * FROM birthdays", conn)
    conn.close()

    return df.to_dict(orient="records")


# -------------------------------
# API 3: Show Data in HTML
# -------------------------------
@app.get("/view", response_class=HTMLResponse)
def view_html():

    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql("SELECT * FROM birthdays", conn)
    conn.close()

    html_content = df.to_html(index=False)

    return f"""
    <html>
        <head>
            <title>Birthday List</title>
        </head>
        <body>
            <h1>🎉 Birthday Records</h1>
            {html_content}
        </body>
    </html>
    """