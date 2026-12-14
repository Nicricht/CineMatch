# CinemaMatch | Guion de video de 5 minutos

No se requiere PowerPoint. Grabar la aplicación real y explicar la ficha. Duración permitida: 3–5 minutos. Objetivo: 4:40–4:55.

## 00:00–01:00 · Problema y datos
**Mostrar:** inicio, catálogo de 100 títulos y brevemente `data/raw/movies.csv` y `src/data.py` (por ejemplo, conversión de tipos y eliminación de duplicados).

“CinemaMatch ayuda a personas que no saben qué película ver, pero recuerdan otra que les gustó. Utilicé un catálogo propio de 100 películas reales, preparado con apoyo de IA y revisión. Contiene título, año, géneros, palabras clave y enlaces de pósteres de TMDb. Con Pandas validé columnas, convertí años e identificadores, eliminé registros incompletos y duplicados, y combiné géneros y palabras clave.”

## 01:00–01:35 · Método
**Mostrar:** `src/recommender.py`, líneas con `fit_transform` y `cosine_similarity`.

“TF-IDF convierte el contenido de las películas en vectores y pondera los términos. La similitud coseno mide qué tan similares son esos vectores. Luego se excluye el título de referencia, se aplican los filtros y se ordenan las recomendaciones. No se entrena un modelo predictivo ni se conecta GPT a la aplicación.”

## 01:35–02:45 · Demo 1
**Mostrar:** Toy Story, género Animation, cambiar años a 2000–2024, nivel mínimo 0.05 y cantidad de 6 a 3; recorrer tarjetas y gráfico.

“Al elegir Toy Story aparecen películas con características parecidas. Puedo filtrar por animación, año y nivel mínimo de parecido, y elegir cuántos resultados quiero. Las tarjetas y el gráfico se actualizan con los controles. La coincidencia mide semejanza de contenido, no la probabilidad de que me guste.”

## 02:45–04:00 · Demo 2
**Mostrar:** retirar Animation, cambiar a Interstellar, elegir Sci-Fi, años 1990–2024, nivel mínimo 0.05, cantidad 6. Recorrer tarjetas y gráfico. Borrar el género para demostrar que es opcional.

“Si cambio a Interstellar y selecciono ciencia ficción, el sistema compara otros temas y obtengo recomendaciones diferentes. El filtro de género es opcional. El gráfico permite comparar fácilmente el parecido de las películas y comprobar el efecto de los cambios.”

## 04:00–04:55 · IA, verificación y aprendizaje
**Mostrar:** ficha, tres prompts registrados y anexo; mostrar salida de `python -m pytest -q` solo si fue ejecutada correctamente.

“Utilicé IA generativa mediante Vibe Coding para apoyar la programación y el diseño, con instrucciones de objetivo, contexto y restricciones. Revisé la aplicación en navegador y detecté defectos como texto ilegible, una tabla redundante y filtros que no podían dejarse vacíos. Con apoyo de IA se corrigieron esos problemas. Las pruebas verifican limpieza, filtros, exclusión del título elegido e inicio. Aprendí a integrar Pandas, TF-IDF, similitud coseno y Streamlit, y a distinguir similitud de una predicción de gustos personales. Muchas gracias.”

Antes de grabar, comprobar ambos escenarios en navegador, ejecutar las pruebas y verificar que la ficha corresponde a la versión de 100 películas. No mencionar resultados de pruebas no comprobados ni inventar porcentajes.
