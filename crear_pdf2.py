
from pathlib import Path
import pymupdf

CARPETA = Path(__file__).resolve().parent / "documentos"
CARPETA.mkdir(exist_ok=True)
archivo = CARPETA / "big_data.pdf"

contenido = [
    (
        "Introduccion a Big Data",
        "Big Data se refiere al manejo de grandes volumenes "
        "de datos que se generan diariamente en diferentes "
        "fuentes de informacion.\n\n"
        "Estos datos pueden provenir de redes sociales, "
        "empresas, dispositivos moviles y sistemas digitales.\n\n"
        "Su analisis permite obtener informacion util para "
        "comprender situaciones y tomar decisiones."
    ),
    (
        "Caracteristicas de Big Data",
        "Big Data se caracteriza principalmente por las "
        "cinco V: volumen, velocidad, variedad, veracidad "
        "y valor.\n\n"
        "El volumen representa la cantidad de datos "
        "almacenados. La velocidad se relaciona con la "
        "rapidez con que se generan y procesan.\n\n"
        "La variedad incluye diferentes formatos de datos, "
        "mientras que la veracidad se refiere a su calidad "
        "y el valor a la utilidad de la informacion."
    ),
    (
        "Procesamiento de datos",
        "El procesamiento de datos consiste en recopilar, "
        "organizar y transformar informacion para facilitar "
        "su analisis.\n\n"
        "Durante este proceso se pueden eliminar datos "
        "duplicados, corregir errores y organizar registros.\n\n"
        "Python es una herramienta utilizada para trabajar "
        "con datos mediante bibliotecas como Pandas y NumPy."
    ),
    (
        "Almacenamiento y analisis",
        "El almacenamiento de datos permite conservar "
        "grandes cantidades de informacion para su "
        "posterior consulta.\n\n"
        "Existen tecnologias como Hadoop y Spark que "
        "facilitan el procesamiento distribuido de datos.\n\n"
        "El analisis de informacion permite identificar "
        "patrones, tendencias y relaciones que ayudan "
        "a mejorar la toma de decisiones."
    ),
]

documento = pymupdf.open()

for titulo, texto in contenido:
    pagina = documento.new_page()
    pagina.insert_text((50, 60), titulo, fontsize=18)
    area = pymupdf.Rect(50, 100, 540, 760)
    pagina.insert_textbox(area, texto, fontsize=12, lineheight=1.5)

documento.save(archivo)
documento.close()

print(f"PDF generado correctamente: {archivo}")
