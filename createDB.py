import sqlite3

# Conectar (o crear) base de datos
conexion = sqlite3.connect("libros.db")
cursor = conexion.cursor()

# Eliminar la tabla si ya existe
cursor.execute("DROP TABLE IF EXISTS libros")

# Crear tabla nueva
cursor.execute('''
    CREATE TABLE libros (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT,
        autor TEXT,
        genero TEXT,
        precio REAL,
        imagen TEXT
    )
''')

# Lista de libros a insertar
libros = [
    ("Romper el Círculo", "Colleen Hoover", "Romance", 69000, "rem.webp"),
    ("Un Amor Agridulce", "Agustina Buera", "Romance", 85000, "agridulce.jpg"),
    ("Lukov con Amor", "Mariana Zapata", "Romance", 65000, "lukov.jpg"),
    ("Boulevard", "Flor Salvador", "Romance", 68000, "boulevard.jpg"),
    ("Antes de Diciembre", "Joana Marcus", "Romance", 76000, "diciembre.jpg"),
    ("Después de Diciembre", "Joana Marcus", "Romance", 79000, "despues.jpg"),
    ("Querido Hermanastro", "Penelope Ward", "Romance", 63000, "hermanastro.jpg"),
    ("Verity", "Colleen Hoover", "Misterio", 89000, "verity.webp"),
    ("La Voz de Archer", "Mia Sheridan", "Romance", 66000, "archer.jpg"),
    ("La Tinta que nos Une", "Paola Calvetti", "Romance", 78000, "tinta.jpg"),
    ("El Año de Gracia", "Kim Liggett", "Fantasía", 78000, "gracia.jpg"),
    ("Una Corte de Rosas y Espinas", "Sarah J. Maas", "Fantasía", 92000, "ROSAS-Y-ESPINAS.jpg"),
    ("Una Corte de Niebla y Furia", "Sarah J. Maas", "Fantasía", 90000, "NIEBLA Y FURIA.webp"),
    ("Una Corte de Alas y Ruina", "Sarah J. Maas", "Fantasía", 95000, "corte-ruina.webp"),
    ("Alas de Sangre", "Rebecca Yarros", "Fantasía", 95000, "alasdesangre.jpg"),
    ("Alas de Hierro", "Rebecca Yarros", "Fantasía", 97000, "alasdehierro.jpg"),
    ("La Selección", "Kiera Cass", "Fantasía", 72000, "seleccion.jpg"),
    ("La Élite", "Kiera Cass", "Fantasía", 73000, "elite.jpg"),
    ("La Elegida", "Kiera Cass", "Fantasía", 74000, "elegida.jpg"),
    ("El Nombre del Viento", "Patrick Rothfuss", "Fantasía", 95000, "viento.jpg"),
    ("Días de Sangre y Resplandor", "Laini Taylor", "Fantasía", 87000, "sangre.jpg"),
    ("Harry Potter y la Piedra Filosofal", "J.K. Rowling", "Fantasía", 89000, "hp1.jpg"),
    ("Harry Potter y la Cámara Secreta", "J.K. Rowling", "Fantasía", 92000, "hp2.jpg"),
    ("Harry Potter y el Prisionero de Azkaban", "J.K. Rowling", "Fantasía", 94000, "hp3.jpg"),
    ("Harry Potter y el Cáliz de Fuego", "J.K. Rowling", "Fantasía", 96000, "hp4.jpg"),
    ("Harry Potter y la Orden del Fénix", "J.K. Rowling", "Fantasía", 97000, "hp5.jpg"),
    ("Harry Potter y el Misterio del Príncipe", "J.K. Rowling", "Fantasía", 98000, "hp6.jpg"),
    ("Harry Potter y las Reliquias de la Muerte", "J.K. Rowling", "Fantasía", 99000, "hp7.jpg"),
    ("Misery", "Stephen King", "Terror", 88000, "misery.jpg"),
    ("Carrie", "Stephen King", "Terror", 84000, "carrie.jpg"),
    ("El Psicoanalista", "John Katzenbach", "Misterio", 79000, "psicoanalista.jpg"),
    ("El Instituto", "Stephen King", "Terror", 93000, "instituto.jpg"),
    ("La Sombra del Viento", "Carlos Ruiz Zafón", "Misterio", 91000, "sombra.jpg"),
    ("Marina", "Carlos Ruiz Zafón", "Misterio", 89000, "marina.jpg"),
    ("Perfectos Mentirosos", "Alex Mirez", "Misterio", 74000, "mentirosos.jpg"),
    ("El Alquimista", "Paulo Coelho", "Ficción", 72000, "alquimista.jpg"),
    ("Brida", "Paulo Coelho", "Ficción", 70000, "brida.jpg"),
    ("Verónika decide morir", "Paulo Coelho", "Ficción", 69000, "veronika.jpg"),
    ("Una Educación", "Tara Westover", "Ficción", 87000, "educacion.jpg"),
    ("Orgullo y Prejuicio", "Jane Austen", "Clásico", 69000, "orgullo.jpg"),
    ("El Principito", "Antoine de Saint-Exupéry", "Clásico", 60000, "principito.jpg"),
    ("Cumbres Borrascosas", "Emily Brontë", "Clásico", 72000, "cumbres.jpg"),
    ("1984", "George Orwell", "Clásico", 75000, "1984.jpg"),
    ("El Retrato de Dorian Gray", "Oscar Wilde", "Clásico", 77000, "dorian.jpg"),
    ("Drácula", "Bram Stoker", "Terror", 85000, "dracula.jpg")
]

# Insertar libros
cursor.executemany("INSERT INTO libros (titulo, autor, genero, precio, imagen) VALUES (?, ?, ?, ?, ?)", libros)

# Guardar cambios y cerrar
conexion.commit()
conexion.close()

print("Tabla 'libros' creada e información insertada con éxito.")
