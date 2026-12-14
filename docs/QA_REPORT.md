# Informe de verificación

**GitHub Actions: ejecución exitosa para la versión de código d9fcdbc7475aba6d53cbf420b167ef3dfdf9b2ae.**

- Rama: `feature/cinematch-mvp`.
- [Ejecución de CI](https://github.com/Nicricht/CineMatch/actions/runs/49381859825).
- El workflow instala dependencias, compila módulos y ejecuta pytest. Se comprobó la conclusión success; no se inspeccionó el registro detallado de esta ejecución para certificar el número exacto de pruebas.
- Se identificaron ocho funciones de prueba en los tres archivos de tests: cuatro de datos, tres del recomendador y una de inicio de Streamlit.

## Alcance
Validación del catálogo, IDs y títulos únicos, limpieza, columnas obligatorias, exclusión de referencia, orden y límite, filtros de año/género, título desconocido e inicio con controles. La prueba de interfaz comprueba el estado inicial y no cubre por sí sola los recorridos completos de selección.

## Validación final en navegador
- Seleccionar Toy Story y Animation; variar años, umbral y cantidad.
- Seleccionar Interstellar y Sci-Fi; comprobar que cambien tarjetas y gráfico.
- Borrar géneros y película de referencia; comprobar que no haya errores.
- Revisar cabecera, contraste y pósteres visibles. No se verificó cada URL del catálogo.
- Adjuntar tres capturas reales o enlace de publicación y grabar el video.

Comandos: `python -m pytest -q` y `python -m compileall -q app.py src tests`.
