# Trabajar en CinemaMatch con GitHub Codespaces

GitHub Codespaces permite desarrollar en un entorno Linux remoto desde Visual Studio Code en el navegador. La configuración de este repositorio instala Python 3.11 y las dependencias del proyecto al crear el entorno.

## Abrir el entorno

1. En GitHub, abre el repositorio `Nicricht/CineMatch`.
2. Selecciona la rama `feature/cinematch-mvp`.
3. Pulsa **Code**.
4. Abre la pestaña **Codespaces**.
5. Selecciona **Create codespace on feature/cinematch-mvp**.
6. Espera a que se abra VS Code y termine la instalación inicial.

No elijas `main`: el trabajo se mantiene en la rama de desarrollo.

## Ejecutar CinemaMatch

Abre **Terminal → New Terminal** y ejecuta:

```bash
streamlit run app.py
```

Codespaces detectará el puerto 8501. Selecciona **Open in Browser** para visualizar la aplicación.

Para detener el servidor, vuelve a la terminal y presiona `Ctrl+C`.

## Ejecutar las pruebas

```bash
pytest -q
python -m compileall -q app.py src tests
```

## Guardar cambios en GitHub

Desde la terminal:

```bash
git status
git add .
git commit -m "describe el cambio realizado"
git push
```

También puedes utilizar el panel **Source Control** de VS Code para revisar los cambios, escribir el mensaje del commit y confirmar.

Los cambios se envían a `feature/cinematch-mvp`; no se modifica `main`.

## Si las dependencias no quedaron instaladas

Ejecuta:

```bash
.venv/bin/python -m pip install -r requirements-dev.txt
```

## Cerrar el entorno

Puedes cerrar la pestaña del navegador. Para ahorrar las horas de uso, vuelve a **Code → Codespaces**, abre el menú de los tres puntos del entorno y selecciona **Stop codespace**. No elimines el Codespace si quieres conservar el entorno y sus archivos no confirmados.
