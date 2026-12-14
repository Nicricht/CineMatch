# Descripción de los datos

## Archivo

`raw/movies.csv` contiene 100 registros (1972–2024) y seis campos: identificador, título, año de estreno, géneros, palabras clave y URL del póster.

## Procedencia

Es un conjunto de elaboración propia para fines académicos. Los títulos y años corresponden a películas existentes; los atributos de géneros y palabras clave fueron preparados con apoyo de IA y revisión para construir una demostración reproducible del recomendador. No se presenta como un dataset oficial, no contiene puntuaciones de usuarios y no representa un catálogo exhaustivo.

Los pósteres se enlazan desde [The Movie Database (TMDb)](https://www.themoviedb.org/). No se usa su API en ejecución; las imágenes externas requieren Internet y no se ha comprobado individualmente la disponibilidad de todas las URL. CinemaMatch no está respaldado ni certificado por TMDb.

## Preparación con Pandas

La función `load_movies()` realiza el tratamiento antes de que la aplicación use los datos: comprueba las columnas, elimina registros incompletos, convierte identificadores y años, normaliza espacios y texto, elimina duplicados y construye el campo de contenido a partir de géneros y palabras clave.

## Limitaciones

- Las palabras clave son etiquetas descriptivas seleccionadas para esta demostración.
- La similitud mide coincidencia entre metadatos, no calidad cinematográfica.
- No se usan datos personales, historial de visualización ni valoraciones de personas.
- Las recomendaciones no deben interpretarse como predicciones de preferencias individuales.
