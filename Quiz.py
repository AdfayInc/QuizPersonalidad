import sys
from PyQt5 import QtWidgets, uic
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from Pregunta import PREGUNTAS
from Resultado import RESULTADOS


class Quiz(QtWidgets.QMainWindow):

    preguntas = PREGUNTAS
    resultados = RESULTADOS

    def __init__(self):
        super().__init__()
        uic.loadUi("Quiz.ui", self)

        self.opciones = [self.rdOpcionUno, self.rdOpcionDos, self.rdOpcionTres]
        self.btnAceptar.clicked.connect(self.Aceptar)

        self.Reiniciar()

    def Reiniciar(self):
        self.indicePregunta = 0
        self.respuestas = []
        self.puntos = {pan: 0 for pan in self.resultados}

        self.imvResultado.hide()
        self.lblDescripcion.hide()
        for opcion in self.opciones:
            opcion.show()
        self.btnAceptar.setText("Aceptar")

        self.MostrarPregunta()

    def MostrarPregunta(self):
        preguntaActual = self.preguntas[self.indicePregunta]

        self.tvTitulo.setText(preguntaActual.pregunta)
        self.LimpiarSeleccion()
        for opcion, texto in zip(self.opciones, preguntaActual.opciones):
            opcion.setText(texto)

        self.statusbar.showMessage(
            f"  Pregunta {self.indicePregunta + 1} de {len(self.preguntas)}")

    def LimpiarSeleccion(self):
        for opcion in self.opciones:
            opcion.setAutoExclusive(False)
            opcion.setChecked(False)
            opcion.setAutoExclusive(True)

    def OpcionSeleccionada(self):
        for indice, opcion in enumerate(self.opciones):
            if opcion.isChecked():
                return indice
        return None

    def Aceptar(self):
        if self.indicePregunta >= len(self.preguntas):
            self.Reiniciar()
            return

        indice = self.OpcionSeleccionada()
        if indice is None:
            QtWidgets.QMessageBox.warning(
                self, "Falta tu respuesta", "Elige una opción antes de continuar.")
            return

        pan = self.preguntas[self.indicePregunta].PanDeOpcion(indice)
        self.respuestas.append(pan)
        self.puntos[pan] += 1
        self.indicePregunta += 1

        if self.indicePregunta < len(self.preguntas):
            self.MostrarPregunta()
        else:
            self.MostrarResultado()

    def CalcularPan(self):
        puntosMaximos = max(self.puntos.values())
        empatados = [pan for pan, puntos in self.puntos.items() if puntos == puntosMaximos]
        if len(empatados) == 1:
            return empatados[0]
        for pan in reversed(self.respuestas):
            if pan in empatados:
                return pan

    def MostrarResultado(self):
        resultado = self.resultados[self.CalcularPan()]

        for opcion in self.opciones:
            opcion.hide()

        self.tvTitulo.setText(resultado.titulo)

        imagen = QPixmap("Images/" + resultado.imagen)
        self.imvResultado.setPixmap(imagen.scaled(
            self.imvResultado.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation))
        self.imvResultado.show()

        self.lblDescripcion.setText(resultado.descripcion)
        self.lblDescripcion.show()

        self.btnAceptar.setText("Jugar otra vez")
        self.statusbar.showMessage("  ¡Quiz terminado!")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    ventana = Quiz()
    ventana.show()
    sys.exit(app.exec())
