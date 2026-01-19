"""
Programa Python para demostrar el uso de constructores y destructores
Autor: CARLOS IVAN LITA VERDESOTO
Fecha: 2026

Este programa muestra cómo funcionan los constructores (__init__) y destructores (__del__)
en diferentes clases que manejan recursos como archivos y conexiones.
"""

import os
import time
from datetime import datetime


class Logger:
    """
    Clase Logger para registrar eventos del ciclo de vida de objetos.
    Demuestra el uso básico de constructores y destructores.
    """

    def __init__(self, nombre_archivo="log.txt"):
        """
        Constructor: Se llama automáticamente cuando se crea una instancia de Logger.
        Inicializa los atributos del objeto y abre el archivo de log.

        Args:
            nombre_archivo (str): Nombre del archivo donde se guardarán los logs
        """
        print(f"[CONSTRUCTOR] Constructor de Logger llamado: Creando logger para {nombre_archivo}")
        self.nombre_archivo = nombre_archivo
        self.archivo = None
        self.abrir_archivo()
        self.log("Logger inicializado")

    def abrir_archivo(self):
        """Método auxiliar para abrir el archivo de log"""
        try:
            self.archivo = open(self.nombre_archivo, 'a', encoding='utf-8')
            print(f"[ARCHIVO ABIERTO] Archivo de log abierto: {self.nombre_archivo}")
        except Exception as e:
            print(f"[ERROR] Error al abrir archivo de log: {e}")
            self.archivo = None

    def log(self, mensaje):
        """
        Método para escribir mensajes en el archivo de log

        Args:
            mensaje (str): Mensaje a registrar
        """
        if self.archivo:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.archivo.write(f"[{timestamp}] {mensaje}\n")
            self.archivo.flush()  # Forzar escritura inmediata
            print(f"[LOG REGISTRADO] Log registrado: {mensaje}")

    def __del__(self):
        """
        Destructor: Se llama automáticamente cuando el objeto va a ser destruido.
        Realiza la limpieza de recursos, como cerrar el archivo.
        NOTA: El momento exacto en que se llama al destructor no está garantizado.
        """
        print(f"[DESTRUCTOR] Destructor de Logger llamado: Limpiando recursos de {self.nombre_archivo}")
        if self.archivo:
            self.log("Logger siendo destruido")
            self.archivo.close()
            print(f"[ARCHIVO CERRADO] Archivo de log cerrado: {self.nombre_archivo}")
            self.archivo = None


class FileManager:
    """
    Clase FileManager para manejar operaciones de archivo.
    Demuestra el manejo de recursos con constructores y destructores.
    """

    contador_instancias = 0

    def __init__(self, ruta_archivo, modo='r'):
        """
        Constructor: Inicializa el gestor de archivos y abre el archivo.

        Args:
            ruta_archivo (str): Ruta del archivo a manejar
            modo (str): Modo de apertura ('r', 'w', 'a', etc.)
        """
        FileManager.contador_instancias += 1
        self.id_instancia = FileManager.contador_instancias

        print(f"[CONSTRUCTOR] Constructor de FileManager #{self.id_instancia} llamado")
        print(f"[ARCHIVO ABIERTO] Intentando abrir archivo: {ruta_archivo} en modo {modo}")

        self.ruta_archivo = ruta_archivo
        self.modo = modo
        self.archivo = None
        self.logger = Logger("file_manager.log")

        # Intentar abrir el archivo
        try:
            self.archivo = open(ruta_archivo, modo, encoding='utf-8')
            self.logger.log(f"FileManager #{self.id_instancia}: Archivo {ruta_archivo} abierto exitosamente")
            print(f"[EXITO] Archivo abierto exitosamente")
        except FileNotFoundError:
            self.logger.log(f"FileManager #{self.id_instancia}: Archivo {ruta_archivo} no encontrado")
            print(f"[ERROR] Archivo no encontrado: {ruta_archivo}")
            self.archivo = None
        except Exception as e:
            self.logger.log(f"FileManager #{self.id_instancia}: Error al abrir archivo - {e}")
            print(f"[ERROR] Error al abrir archivo: {e}")
            self.archivo = None

    def leer_contenido(self):
        """
        Lee el contenido del archivo si está abierto en modo lectura

        Returns:
            str: Contenido del archivo o None si hay error
        """
        if not self.archivo or 'r' not in self.modo:
            print(f"[ERROR] No se puede leer: archivo no abierto en modo lectura")
            return None

        try:
            self.archivo.seek(0)  # Volver al inicio del archivo
            contenido = self.archivo.read()
            self.logger.log(f"FileManager #{self.id_instancia}: Contenido leído ({len(contenido)} caracteres)")
            print(f"[CONTENIDO LEIDO] Contenido leído: {len(contenido)} caracteres")
            return contenido
        except Exception as e:
            self.logger.log(f"FileManager #{self.id_instancia}: Error al leer - {e}")
            print(f"[ERROR] Error al leer archivo: {e}")
            return None

    def escribir_contenido(self, contenido):
        """
        Escribe contenido en el archivo si está abierto en modo escritura

        Args:
            contenido (str): Contenido a escribir
        """
        if not self.archivo or 'w' not in self.modo and 'a' not in self.modo:
            print(f"[ERROR] No se puede escribir: archivo no abierto en modo escritura")
            return False

        try:
            self.archivo.write(contenido)
            self.archivo.flush()
            self.logger.log(f"FileManager #{self.id_instancia}: Escritos {len(contenido)} caracteres")
            print(f"[CONTENIDO ESCRITO] Contenido escrito: {len(contenido)} caracteres")
            return True
        except Exception as e:
            self.logger.log(f"FileManager #{self.id_instancia}: Error al escribir - {e}")
            print(f"[ERROR] Error al escribir archivo: {e}")
            return False

    def __del__(self):
        """
        Destructor: Cierra el archivo y libera recursos.
        Se llama cuando el objeto FileManager va a ser destruido.
        """
        print(f"[DESTRUCTOR] Destructor de FileManager #{self.id_instancia} llamado")

        if self.archivo:
            self.archivo.close()
            self.logger.log(f"FileManager #{self.id_instancia}: Archivo cerrado")
            print(f"[ARCHIVO CERRADO] Archivo cerrado: {self.ruta_archivo}")
            self.archivo = None

        # El logger también será destruido automáticamente
        FileManager.contador_instancias -= 1
        print(
            f"[ESTADISTICA] FileManager #{self.id_instancia} destruido. Instancias activas: {FileManager.contador_instancias}")


class DatabaseConnection:
    """
    Clase DatabaseConnection para simular una conexión a base de datos.
    Demuestra el manejo de conexiones y limpieza en destructores.
    """

    def __init__(self, host="localhost", puerto=5432, nombre_db="test_db"):
        """
        Constructor: Establece los parámetros de conexión y simula la conexión.

        Args:
            host (str): Host de la base de datos
            puerto (int): Puerto de conexión
            nombre_db (str): Nombre de la base de datos
        """
        print(f"[CONSTRUCTOR] Constructor de DatabaseConnection llamado")
        print(f"[CONECTANDO] Conectando a {host}:{puerto}/{nombre_db}")

        self.host = host
        self.puerto = puerto
        self.nombre_db = nombre_db
        self.conectado = False
        self.logger = Logger("database.log")

        # Simular conexión
        self.simular_conexion()

    def simular_conexion(self):
        """Simula el proceso de conexión a la base de datos"""
        print("[PROCESO] Estableciendo conexión...")
        time.sleep(0.5)  # Simular tiempo de conexión

        # Simular éxito o fallo de conexión
        import random
        if random.random() > 0.2:  # 80% de éxito
            self.conectado = True
            self.logger.log(f"Conexión establecida a {self.host}:{self.puerto}/{self.nombre_db}")
            print(f"[EXITO] Conexión establecida exitosamente")
        else:
            self.conectado = False
            self.logger.log(f"Fallo al conectar a {self.host}:{self.puerto}/{self.nombre_db}")
            print(f"[ERROR] Fallo al conectar a la base de datos")

    def ejecutar_query(self, query):
        """
        Simula la ejecución de una query en la base de datos

        Args:
            query (str): Query a ejecutar

        Returns:
            bool: True si la ejecución fue exitosa, False en caso contrario
        """
        if not self.conectado:
            print(f"[ERROR] No se puede ejecutar query: no hay conexión activa")
            return False

        print(f"[QUERY] Ejecutando query: {query}")
        self.logger.log(f"Query ejecutado: {query}")

        # Simular tiempo de ejecución
        time.sleep(0.2)
        print(f"[EXITO] Query ejecutada exitosamente")
        return True

    def __del__(self):
        """
        Destructor: Cierra la conexión a la base de datos.
        Asegura que los recursos se liberen correctamente.
        """
        print(f"[DESTRUCTOR] Destructor de DatabaseConnection llamado")

        if self.conectado:
            print("[CERRANDO] Cerrando conexión a la base de datos...")
            time.sleep(0.2)  # Simular tiempo de cierre
            self.conectado = False
            self.logger.log(f"Conexión cerrada a {self.host}:{self.puerto}/{self.nombre_db}")
            print(f"[CONEXION CERRADA] Conexión cerrada exitosamente")
        else:
            print("[INFO] No había conexión activa que cerrar")


def demostrar_constructores_destructores():
    """
    Función principal que demuestra el uso de constructores y destructores.
    Crea instancias de diferentes clases y muestra su ciclo de vida.
    """
    print("=" * 60)
    print("DEMOSTRACIÓN DE CONSTRUCTORES Y DESTRUCTORES EN PYTHON")
    print("=" * 60)

    print("\n[INICIO] Iniciando demostracion...")

    # Demostración 1: Uso básico de Logger
    print("\n" + "-" * 40)
    print("DEMO 1: Clase Logger")
    print("-" * 40)

    logger_demo = Logger("demo.log")
    logger_demo.log("Este es un mensaje de prueba")
    logger_demo.log("La demostración está en progreso")

    # Demostración 2: FileManager con archivo temporal
    print("\n" + "-" * 40)
    print("DEMO 2: Clase FileManager")
    print("-" * 40)

    # Crear archivo temporal
    archivo_temp = "temporal.txt"
    fm_escritura = FileManager(archivo_temp, 'w')
    if fm_escritura.archivo:
        fm_escritura.escribir_contenido("Hola, este es un archivo de prueba.\n")
        fm_escritura.escribir_contenido("Demonstración de constructores y destructores.\n")

    # Leer el archivo
    fm_lectura = FileManager(archivo_temp, 'r')
    if fm_lectura.archivo:
        contenido = fm_lectura.leer_contenido()
        if contenido:
            print(f"[CONTENIDO] Contenido del archivo:\n{contenido}")

    # Demostración 3: DatabaseConnection
    print("\n" + "-" * 40)
    print("DEMO 3: Clase DatabaseConnection")
    print("-" * 40)

    db_conn = DatabaseConnection("localhost", 3306, "demo_db")
    if db_conn.conectado:
        db_conn.ejecutar_query("SELECT * FROM usuarios")
        db_conn.ejecutar_query("INSERT INTO logs VALUES ('demo')")

    # Demostración 4: Múltiples instancias y recolección de basura
    print("\n" + "-" * 40)
    print("DEMO 4: Múltiples instancias")
    print("-" * 40)

    print("Creando múltiples FileManager...")
    fm1 = FileManager("test1.txt", 'w')
    fm2 = FileManager("test2.txt", 'w')
    fm3 = FileManager("test3.txt", 'w')

    print(f"Instancias activas: {FileManager.contador_instancias}")

    # Eliminar referencias explícitamente
    print("\nEliminando referencias...")
    del fm1
    del fm2
    del fm3

    # Forzar recolección de basura
    import gc
    print("Forzando recolección de basura...")
    gc.collect()

    print("\n" + "=" * 60)
    print("DEMOSTRACIÓN COMPLETADA")
    print("=" * 60)

    print("\n[RESUMEN] Resumen:")
    print("- Los constructores (__init__) se llaman automáticamente al crear objetos")
    print("- Los destructores (__del__) se llaman cuando los objetos son destruidos")
    print("- Los destructores son importantes para liberar recursos")
    print("- El momento exacto de ejecución del destructor no está garantizado")
    print("- Siempre incluir limpieza de recursos en los destructores")

    print("\n[ARCHIVOS] Archivos creados:")
    print("- demo.log: Logs de la clase Logger")
    print("- file_manager.log: Logs de la clase FileManager")
    print("- database.log: Logs de la clase DatabaseConnection")
    print("- temporal.txt: Archivo temporal de prueba")


if __name__ == "__main__":
    """
    Punto de entrada principal del programa.
    Ejecuta la demostración de constructores y destructores.
    """
    demostrar_constructores_destructores()
