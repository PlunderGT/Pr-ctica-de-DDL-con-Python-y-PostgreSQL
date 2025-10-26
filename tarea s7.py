import psycopg2
from psycopg2 import sql

# Conexión a PostgreSQL
conn = psycopg2.connect(
    host='localhost',
    port=5432,
    user='postgres',
    password='yourpassword',
    dbname='postgres'
)
cur = conn.cursor()

def mostrar_estructura(tabla):
    """Muestra las columnas y restricciones de la tabla."""
    print(f"\n📋 Estructura actual de la tabla '{tabla}':")
    cur.execute(sql.SQL("""
        SELECT column_name, data_type
        FROM information_schema.columns
        WHERE table_name = %s
        ORDER BY ordinal_position;
    """), [tabla])
    columnas = cur.fetchall()
    for col in columnas:
        print(f"  - {col[0]} ({col[1]})")

    cur.execute(sql.SQL("""
        SELECT constraint_name, constraint_type
        FROM information_schema.table_constraints
        WHERE table_name = %s;
    """), [tabla])
    restricciones = cur.fetchall()
    for r in restricciones:
        print(f"  * Restricción: {r[0]} ({r[1]})")

cur.execute("""
DROP TABLE IF EXISTS empleados CASCADE;
DROP TABLE IF EXISTS departamentos CASCADE;
""")
conn.commit()

# ---- CREAR TABLAS ----
cur.execute("""
CREATE TABLE IF NOT EXISTS empleados (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    edad INT
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS departamentos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100)
);
""")
conn.commit()
print("✅ Tablas creadas correctamente")
mostrar_estructura("empleados")
mostrar_estructura("departamentos")

# ---- AGREGAR COLUMNA ----
cur.execute("""
ALTER TABLE empleados ADD COLUMN salario DECIMAL(10,2);
""")
conn.commit()
print("\n✅ Columna 'salario' agregada")
mostrar_estructura("empleados")

# ---- RENOMBRAR COLUMNA ----
cur.execute("""
ALTER TABLE empleados RENAME COLUMN nombre TO nombre_completo;
""")
conn.commit()
print("\n✅ Columna 'nombre' renombrada a 'nombre_completo'")
mostrar_estructura("empleados")

# ---- ELIMINAR COLUMNA ----
cur.execute("""
ALTER TABLE empleados DROP COLUMN edad;
""")
conn.commit()
print("\n✅ Columna 'edad' eliminada")
mostrar_estructura("empleados")

# ---- AGREGAR CONSTRAINT CHECK ----
cur.execute("""
ALTER TABLE empleados ADD CONSTRAINT chk_salario CHECK (salario > 0);
""")
conn.commit()
print("\n✅ CHECK agregado (salario > 0)")
mostrar_estructura("empleados")

# ---- ELIMINAR TABLA ----
cur.execute("""
DROP TABLE IF EXISTS departamentos;
""")
conn.commit()
print("\n✅ Tabla 'departamentos' eliminada")

# Verificación de tablas existentes
cur.execute("""
SELECT table_name FROM information_schema.tables
WHERE table_schema='public';
""")
tablas = cur.fetchall()
print("\n📦 Tablas actuales en la base de datos:")
for t in tablas:
    print("  -", t[0])

# Cerrar conexión
cur.close()
conn.close()
print("\n🔒 Conexión cerrada.")

