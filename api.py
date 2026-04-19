from fastapi import FastAPI
import psycopg2

app = FastAPI()

def get_connection():
    return psycopg2.connect(
        host="localhost",
        port="5432",
        database="rpa_financiero",
        user="postgres",
        password="123"
    )

# 🏠 Ruta base (para que no salga Not Found)
@app.get("/")
def home():
    return {"mensaje": "API de cartera funcionando 🚀"}

# 📊 Endpoint principal
@app.get("/cartera")
def get_cartera(entidad: str = None, tipo: str = None):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT nombre_entidad, fecha_corte, producto, tipo_cartera, saldo
        FROM cartera
        WHERE (%s IS NULL OR nombre_entidad ILIKE %s)
        AND (%s IS NULL OR tipo_cartera ILIKE %s)
        LIMIT 100
    """

    cursor.execute(query, (
        entidad, f"%{entidad}%" if entidad else None,
        tipo, f"%{tipo}%" if tipo else None
    ))

    data = cursor.fetchall()

    result = [
        {
            "entidad": row[0],
            "fecha": str(row[1]),
            "producto": row[2],
            "tipo": row[3],
            "saldo": float(row[4]) if row[4] else 0
        }
        for row in data
    ]

    cursor.close()
    conn.close()

    return result


# 📈 Resumen por tipo de cartera
@app.get("/resumen")
def resumen():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT tipo_cartera, SUM(saldo)
        FROM cartera
        GROUP BY tipo_cartera
    """)

    data = cursor.fetchall()

    result = [
        {"tipo": row[0], "total": float(row[1]) if row[1] else 0}
        for row in data
    ]

    cursor.close()
    conn.close()

    return result