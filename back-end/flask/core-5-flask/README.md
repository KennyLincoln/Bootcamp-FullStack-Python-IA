# Generador de tableros de lotería con Flask

Aplicación formativa que genera tableros de lotería de tamaño configurable usando Python y Flask.

## Funcionalidades

- genera cartas aleatorias sin repetición;
- permite seleccionar el número de filas y columnas desde la URL;
- renderiza el tablero mediante plantillas Jinja;
- aplica estilos CSS a las casillas.

## Tecnologías

- Python 3.12
- Flask
- HTML / Jinja
- CSS

## Ejecución local

```bash
git clone https://github.com/KennyLincoln/core-5-flask.git
cd core-5-flask
python -m venv .venv
```

Activa el entorno virtual, instala Flask y ejecuta:

```bash
pip install flask
python server.py
```

Abre `http://127.0.0.1:5000/loteria`.

Ejemplos:

- `/loteria`: tablero 4 × 4;
- `/loteria/5`: cinco filas y cuatro columnas;
- `/loteria/5/6`: cinco filas y seis columnas.

## Estado

Proyecto de aprendizaje orientado a rutas dinámicas, funciones y plantillas de Flask.

## Autor

Kenny Bugueño Sotelo  
[LinkedIn](https://www.linkedin.com/in/klbs/) · [GitHub](https://github.com/KennyLincoln)
