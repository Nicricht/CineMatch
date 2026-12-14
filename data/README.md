# Descripción de los datos

## Archivo

`raw/movies.csv` contiene 64 registros y cinco campos: identificador, título, año de estreno, géneros y palabras clave.

## Procedencia

Es un conjunto de elaboración propia para fines académicos. Los títulos y años corresponden a películas existentes; los atributos de géneros y palabras clave fueron organizados manualmente para construir una demostración reproducible del recomendador. No se presenta como un dataset oficial, no contiene puntuaciones de usuarios y no representa un catálogo exhaustivo.

## Preparación con Pandas

La función `load_movies()` realiza el tratamiento antes de que la aplicación use los datos: comprueba las columnas, elimina registros incompletos, convierte identificadores y años, normaliza espacios y texto, elimina duplicados y construye el campo de contenido a partir de géneros y palabras clave.

## Limitaciones

- Las palabras clave son etiquetas descriptivas seleccionadas para esta demostración.
- La similitud mide coincidencia entre metadatos, no calidad cinematográfica.
- No se usan datos personales, historial de visualización ni valoraciones de personas.
- Las recomendaciones no deben interpretarse como predicciones de preferencias individuales.