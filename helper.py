import mysql.connector as mc

import mysql.connector
from mysql.connector import Error

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = ""
DB_DATABASE = "projet_1"

def get_db():
    """Fournit un curseur par requête et ferme la connexion ensuite"""
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_DATABASE
        )
        cursor = conn.cursor(dictionary=True)
        yield cursor
    except Error as e:
        print(f"Erreur de connexion: {e}")
        raise mc.HTTPException(status_code=500, detail="Impossible de se connecter")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

