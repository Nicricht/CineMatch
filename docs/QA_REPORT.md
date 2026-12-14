# Informe de verificación

**GitHub Actions: ejecución exitosa para la versión de código `d9fcdbc7475aba6d53cbf420b167ef3dfdf9b2ae`.**

- Rama: `feature/cinematch-mvp`.
- [Ejecución de CI](https://github.com/Nicricht/CineMatch/actions/runs/49381859825).
- El workflow instala dependencias, compila módulos y ejecuta pytest. La ejecución terminó con conclusión `success`; no se inspeccionó el registro detallado de esa ejecución para certificar el número exacto de pruebas ejecutadas.
- Se identificaron ocho funciones de prueba en los tres archivos de tests: cuatro de datos, tres del recomendador y una de inicio de Streamlit.

## Alcance de las pruebas automatizadas

Validación del catálogo, IDs y títulos únicos, limpieza, columnas obligatorias, exclusión de referencia, orden y límite, filtros de año/género, título desconocido e inicio con controles. La prueba de interfaz comprueba el estado inicial y no cubre por sí sola los recorridos completos de selección.

## Revisión final en navegador

- Se revisó el escenario Toy Story con el género Animation y se capturó la actualización de recomendaciones.
- Se revisó el escenario Interstellar con el género Sci-Fi y se capturó un conjunto diferente de recomendaciones.
- Se capturó la pantalla inicial con el catálogo de películas para explorar antes de elegir una referencia.
- Se revisaron visualmente cabecera, contraste, selectores, pósteres, tarjetas y gráfico.
- La tabla de detalle se retiró por redundancia; el gráfico Plotly permanece como visualización dinámica.
- Las tres capturas se compilaron en un PDF de evidencias y el video de demostración se compartió en [Drive](https://drive.google.com/drive/folders/1mSVSPb0mdIFa7nurfVf6NyzyhYEGlJAe).
- No se verificó individualmente la disponibilidad de cada URL de póster externo.

Comandos de validación: `python -m pytest -q` y `python -m compileall -q app.py src tests`.
