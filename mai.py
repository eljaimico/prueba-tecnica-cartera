import pandas as pd
from sqlalchemy import create_engine

# 📥 Cargar datos
def cargar_datos():
    df = pd.read_csv("Distribución_de_cartera_por_producto_20260416.csv", low_memory=False)
    return df

# 🧹 Limpiar datos
def limpiar_datos(df):
    columnas_saldo = [
        '(18) Calificación de Riesgo A / Saldo',
        '(20) Calificación de Riesgo B / Saldo',
        '(22) Calificación de Riesgo C / Saldo',
        '(24) Calificación de Riesgo D / Saldo',
        '(26) Calificación de Riesgo E / Saldo'
    ]

    for col in columnas_saldo:
        df[col] = df[col].astype(str)
        df[col] = df[col].str.replace('.', '', regex=False)  # quitar miles
        df[col] = df[col].str.replace(',', '.', regex=False)  # decimal
        df[col] = pd.to_numeric(df[col], errors='coerce')

    df['FECHA_CORTE'] = pd.to_datetime(df['FECHA_CORTE'], errors='coerce')

    return df

# 🐘 Guardar en PostgreSQL (CON ENTIDADES Y UNPIVOT 🔥)
def guardar_en_postgres(df):
    engine = create_engine("postgresql://postgres:477631024@localhost:5432/rpa_financiero")

    columnas_saldo = [
        '(18) Calificación de Riesgo A / Saldo',
        '(20) Calificación de Riesgo B / Saldo',
        '(22) Calificación de Riesgo C / Saldo',
        '(24) Calificación de Riesgo D / Saldo',
        '(26) Calificación de Riesgo E / Saldo'
    ]

    # 🔥 UNPIVOT (CLAVE DEL ÉXITO)
    df_melt = df.melt(
        id_vars=['NOMBREENTIDAD', 'FECHA_CORTE', 'DESC_RENGLON'],
        value_vars=columnas_saldo,
        var_name='tipo_cartera',
        value_name='saldo'
    )

    # 🧹 Limpiar nombres
    df_melt['tipo_cartera'] = df_melt['tipo_cartera'].str.extract(r'Riesgo ([A-E])')
    df_melt['tipo_cartera'] = 'Riesgo ' + df_melt['tipo_cartera']

    # Renombrar columnas
    df_melt.columns = ['nombre_entidad', 'fecha_corte', 'producto', 'tipo_cartera', 'saldo']

    # ❗ eliminar nulos
    df_melt = df_melt.dropna(subset=['saldo'])

    # Guardar en DB
    df_melt.to_sql('cartera', engine, if_exists='replace', index=False)

    print("🔥 Datos completos guardados en PostgreSQL")

# 🚀 MAIN
def main():
    df = cargar_datos()
    df = limpiar_datos(df)

    print("Datos listos:")
    print(df.head())

    print("\nTipos de datos:")
    print(df.dtypes)

    print("\nValores nulos:")
    print(df.isnull().sum())

    print("\nRango de fechas:")
    print(df['FECHA_CORTE'].min())
    print(df['FECHA_CORTE'].max())

    # Guardar CSV limpio (opcional)
    df.to_csv("datos_limpios.csv", index=False)
    print("\nArchivo guardado como datos_limpios.csv")

    # 🔥 Guardar en Postgres
    guardar_en_postgres(df)

# ▶️ EJECUCIÓN
if __name__ == "__main__":
    main()








