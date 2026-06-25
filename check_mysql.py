import mysql.connector

print("TRYING FULL CONNECT...")

try:
    conn = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="Manish@2003",
        database="facerecognition",
        use_pure=True,
        connection_timeout=3
    )

    print("FULL CONNECTION SUCCESS")

    conn.close()

except Exception as e:
    print("FAILED")
    print(e)