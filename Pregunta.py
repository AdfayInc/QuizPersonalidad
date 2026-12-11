from dataclasses import dataclass

@dataclass
class Pregunta:
    pregunta : str
    opciones : list[str]
    panes : list[str]       

    def PanDeOpcion(self, indice: int) -> str:
        return self.panes[indice]


PREGUNTAS = [
    Pregunta(
        "Es domingo en la mañana, ¿qué haces?",
        ["Torta en mano y a hacer mandados",
        "Chocolate caliente y platicar en familia",
        "Voy al tianguis a ver qué encuentro"],
        ["Bolillo", "Concha", "Cocol"]
    ),
    Pregunta(
        "¿Cómo te describen tus amigos?",
        ["El más dulce y alegre del grupo",
        "El auténtico, no cambia por nadie",
        "El que siempre está cuando lo necesitan"],
        ["Concha", "Cocol", "Bolillo"]
    ),
    Pregunta(
        "Hay un problema en el grupo, ¿qué haces?",
        ["Lo resuelvo rápido y seguimos",
        "Digo lo que pienso, aunque no guste",
        "Hago reír a todos para calmar los ánimos"],
        ["Bolillo", "Cocol", "Concha"]
    ),
    Pregunta(
        "¿Cuál es tu plan ideal para un viernes en la noche?",
        ["Ir a una peña a escuchar música tradicional",
        "Noche de pelis con pan dulce y cobijas",
        "Ayudar a un amigo con su mudanza y luego unos tacos"],
        ["Cocol", "Concha", "Bolillo"]
    ),
]
