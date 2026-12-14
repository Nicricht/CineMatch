# CinemaMatch

CinemaMatch ayuda a descubrir películas similares a partir de un título de referencia. La persona elige una película, ajusta filtros y recibe recomendaciones explicables según géneros y palabras clave.

## Desarrollar en GitHub Codespaces

El repositorio incluye una configuración de desarrollo para abrir el proyecto en Visual Studio Code desde el navegador. Consulta [docs/CODESPACES.md](docs/CODESPACES.md).

1. Abre este repositorio y selecciona la rama `feature/cinematch-mvp`.
2. Pulsa **Code → Codespaces → Create codespace on feature/cinematch-mvp**.
3. Espera a que se instalen las dependencias.
4. En la terminal integrada ejecuta `python -m streamlit run app.py`.
5. Abre el puerto 8501 cuando Codespaces lo indique.

## Ejecutar localmente

En Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m streamlit run app.py
```

En macOS/Linux, activa el entorno con `source .venv/bin/activate`.

## Funcionalidades

- Selección de una película de referencia.
- Filtro por géneros y rango de años.
- Umbral mínimo de similitud.
- Selección de la cantidad de recomendaciones.
- Resultados en tarjetas con póster y gráfico dinámico de similitud.

## Tecnologías

Python, Streamlit, Pandas, scikit-learn, Plotly y Pytest.

## Datos

El proyecto contiene 100 películas reales con atributos temáticos preparados para esta demostración. Es un conjunto de elaboración propia preparado con apoyo de IA y revisión, no un catálogo oficial ni una base de valoraciones de usuarios. Los pósteres se enlazan desde TMDb y requieren conexión a Internet. Consulta [data/README.md](data/README.md).

## Método de recomendación

Se aplica TF-IDF sobre géneros y palabras clave y se calcula similitud coseno entre películas. Es un recomendador basado en contenido: no aprende preferencias personales ni predice gustos. Consulta [docs/METHODOLOGY.md](docs/METHODOLOGY.md).

## Pruebas

```bash
pytest -q
python -m compileall -q app.py src tests
```

La integración continua confirmó una ejecución exitosa para el commit de código d9fcdbc; consulta el alcance y los pendientes en el informe. Consulta [docs/QA_REPORT.md](docs/QA_REPORT.md).

## Entrega académica

- [Ficha del proyecto](docs/PROJECT_SHEET.md)
- [Prompts documentados](docs/PROMPTS.md)
- [Trazabilidad de la rúbrica](docs/RUBRIC_TRACEABILITY.md)
- [Informe de verificación](docs/QA_REPORT.md)
- [Presentación y guion de cinco minutos](docs/PRESENTATION.md)
- [Instrucciones de publicación](docs/DEPLOYMENT.md)

La aplicación no necesita API keys ni almacena datos personales.
