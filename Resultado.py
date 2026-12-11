from dataclasses import dataclass

@dataclass
class Resultado:
    titulo : str
    descripcion : str
    imagen : str        # nombre del archivo dentro de la carpeta Images


# Resultado que corresponde a cada pan
RESULTADOS = {
    "Bolillo": Resultado(
        "¡Eres un Bolillo!",
        "Sencillo, confiable y vas con todo: en torta, con frijoles o solito. "
        "Siempre estás ahí cuando te necesitan... hasta para el susto.",
        "bolillo.png"
    ),
    "Concha": Resultado(
        "¡Eres una Concha!",
        "Dulce, alegre y el favorito de todos. Llegas con estilo y alegras "
        "cualquier merienda con un chocolate caliente.",
        "concha.png"
    ),
    "Cocol": Resultado(
        "¡Eres un Cocol!",
        "Tradicional y con carácter, con tu toque de anís y piloncillo. "
        "No eres para todos, pero quien te conoce no te cambia por nada.",
        "cocol.png"
    )}

