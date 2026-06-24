# Importar el módulo 'pymongo' para la interacción con MongoDB 
import pymongo 

# Intentar crear un cliente MongoDB y conectarse al servidor 
try : 
    # Crear un MongoClient para conectarse al servidor MongoDB local
     client = pymongo.MongoClient( "mongodb://localhost:27017/" ) 

    # Seleccionar una base de datos específica llamada 'your_database_name'
     database = client[ "your_database_name" ] 

    # Imprimir un mensaje que indique una conexión exitosa 
    print ( "Conectado a MongoDB" ) 

except Exception as e: 
    # Manejar excepciones e imprimir un mensaje de error si la conexión falla 
    print ( f"Error: {e} " )



# Crear una conexion:
# Intentar crear una colección 'students' dentro de la base de datos seleccionada 
try : 
    # Creando una colección llamada 'students' dentro de la base de datos seleccionada
     collection = db[ "students" ] 

    # Imprimir un mensaje que indique que la creación de la colección fue exitosa 
    print ( "Colección 'students' creada con éxito" ) 

except Exception as e: 
    # Manejar excepciones e imprimir un mensaje de error si la creación de la colección falla 
    print ( f"Error: {e} " )


# Insertar datos
# Método para insertar datos de estudiantes en la colección 'students' 
def  insert ( self, student ): 
    try : 
        # Creando un diccionario con detalles de los estudiantes
         data = { 
            '_id' : student.sid, 
            'username' : student.username, 
            'email' : student.email, 
            'year' : student.year, 
            'department' : student.department 
        } 

        # Insertando los datos de los estudiantes en la colección 'students' y obteniendo el ID insertado
         sid = self.collection.insert_one(data).inserted_id 

        # Imprimiendo un mensaje que indica la inserción exitosa de datos con el ID obtenido 
        print ( f"Datos insertados con ID: {sid} " ) 
    except Exception as e: 
        # Manejando excepciones e imprimiendo un mensaje de error si falla la inserción de datos 
        print ( f"Error: {e} " )

# obtener datos
# Método para obtener todos los datos de los estudiantes de la colección 'students' 
def  fetch_all ( self ): 
    # Consulta la colección 'students' para encontrar todos los datos
     data = self .collection.find() 
    return data

## actualizar datos
# Método para actualizar los datos de un estudiante específico según su ID de estudiante 
def  update ( self , sid, student ): 
    # Creando un diccionario con los detalles actualizados del estudiante
     data = { 
        'username' : student.username, 
        'email' : student.email, 
        'year' : student.year, 
        'department' : student.department 
    } 
    # Actualizando los datos del estudiante en la colección 'students' 
    self .collection.update_one({ '_id' : sid}, { "$set" : data})


#eliminar datos

# Método para eliminar los datos de un estudiante específico según su ID de estudiante 
def  delete ( self , sid ): 
    # Elimina los datos de un estudiante de la colección 'students' según su ID de estudiante 
    self .collection.delete_one({ '_id' : sid})

# manejo de datosfinally:
    # Close the MongoDB client if it was initialized
    if client is not None:
        client.close()
        print("Connection closed.")