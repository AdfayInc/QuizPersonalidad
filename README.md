# ¿Qué pan mexicano eres? — Quiz de personalidad

Aplicación de escritorio en Python + PyQt5 (Programación Orientada a Objetos, 3A).
El usuario contesta 4 preguntas, una a la vez y con una sola respuesta, y al final
descubre qué pan mexicano es: **Bolillo**, **Concha** o **Cocol**.

## Cómo ejecutarla

```bash
pip install -r requirements.txt
python Quiz.py
```

## Estructura

```
QuizPersonalidad
|- Quiz.ui          interfaz hecha en Qt Designer
|- Quiz.py          ventana principal y lógica del quiz (clase Quiz)
|- Pregunta.py      clase Pregunta y banco de preguntas
|- Resultado.py     clase Resultado y resultado de cada pan
|- preguntas.txt    diseño del cuestionario y de los resultados
|- Images
   |- bolillo.png
   |- concha.png
   |- cocol.png
```

## Criterio del resultado

Cada opción suma un punto de peso a un pan. Al terminar, gana el pan con más
peso acumulado. Si hay empate (2 y 2), gana el pan de la última respuesta.

## Comportamiento

- Al iniciar se muestra la primera pregunta con sus tres opciones.
- Si se presiona **Aceptar** sin elegir opción, aparece un aviso y no avanza.
- Al terminar se ocultan las opciones y se muestran el resultado, su imagen y su descripción.
- El botón **Jugar otra vez** reinicia el cuestionario.

## Integrantes

| Nombre | Matrícula |
|--------|-----------|
| Cortes Rodríguez Josue | 253110501 |
|Aceves Guerra Melany Michel |253111919|
|Cabrera Flores Miguel Angel |253110228|
