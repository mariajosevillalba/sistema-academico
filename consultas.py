from conexion import conectar

def listar_alumnos_con_programa():
    conn= conectar()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT alumnos.id, alumnos.nombre, alumnos.email, programas.nombre, alumnos.nota
            FROM alumnos
            INNER JOIN programas
            ON alumnos.programa_id = programas.id
            ORDER BY alumnos.nombre

        """)

        resultados = cursor.fetchall()

        print("\n LISTADO DE ALUMNOS:\n")

        for fila in resultados:
            print(f"ID: {fila[0]} | Nombre: {fila[1]} | Email: {fila[2]} | Programa: {fila[3]} | Nota: {fila[4]}")

    except Exception as e:
        print("Error: " , e)

    finally:
        cursor.close()
        conn.close()
