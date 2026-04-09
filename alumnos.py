from conexion import conectar

def crear_alumno(nombre, email, programa_id):
    if not nombre or not email:
        print("Datos invalidos")
        return
    
    conn = conectar()
    cursor = conn.cursor()

    try: 
        cursor.execute(
            "INSERT INTO alumnos (nombre, email, programa_id) VALUES (%s, %s, %s)",
            (nombre, email, programa_id)
        )
        conn.commit()
        print("Alumno registrado")

    except Exception as e:
        print("Error: ", e)

    finally:
        cursor.close()
        conn.close()

def elimnar_alumno(id_alumno):
    conn = conectar()

    if conn is None:
        print("No hay conexion")
        return
    cursor = conn.cursor()

    try: 
        cursor.execute(
            "DELETE FROM alumnos WHERE id = %s",
            (id_alumno,)
        )

        if cursor.rowcount == 0:
            print("No existe un alumno con ese ID")
        else:
            conn.commit()
            print("Alumno eliminado correctamente")

    except Exception as e:
        print("Error: ", e)

    finally:
        cursor.close()
        conn.close()


