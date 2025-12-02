from flask import Flask
import mysql.connector
app = Flask(__name__)
@app.route('/')
def home():
    # Connect to MySQL/MariaDB
    conn = mysql.connector.connect(
        host="localhost",
        user="aleksi",
        password="Vahvasalasana123",
        database="exampledb"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT 'Hello from MySQL!'")
    msg = cursor.fetchone()[0]

    # Toinen kysely: kellonaika MySQL:ltä
    cursor.execute("SELECT NOW()")
    now = cursor.fetchone()[0]
    # Clean up
    cursor.close()
    conn.close()
    return f"<h1>{msg}</h1><p>Kellonaika MySQL:ltä: {now}</p>"
# if __name__ == '__main__':
#    app.run(host='0.0.0.0', port=5000)
