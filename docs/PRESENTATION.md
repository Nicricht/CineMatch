# Presentación CinemaMatch: cinco minutos

**Duración total: 5:00 minutos.** La demostración ocupa dos minutos.

## Diapositiva 1. CinemaMatch · 0:15
**En pantalla:** CinemaMatch · Recomendador de películas basado en contenido.

**Guion:**  
“Hola. Presento CinemaMatch, una aplicación que ayuda a descubrir películas a partir de otra que la persona ya conoce. La propuesta es reducir el tiempo de búsqueda y permitir ajustar las recomendaciones.”

## Diapositiva 2. Problema y persona usuaria · 0:30
**En pantalla:** Elegir qué ver puede tomar tiempo. Usuario: persona que conoce una película y busca alternativas.

**Guion:**  
“Muchas veces sabemos qué tipo de película queremos, pero no tenemos un título nuevo en mente. CinemaMatch está pensado para quien recuerda una película que disfrutó y quiere encontrar opciones similares sin recorrer listas extensas.”

## Diapositiva 3. Datos y preparación · 0:35
**En pantalla:** 64 películas · título · año · géneros · palabras clave · Pandas.

**Guion:**  
“Usamos un conjunto de elaboración propia con 64 películas reales. Incluye título, año, géneros y palabras clave curadas para la demostración. Con Pandas validamos columnas, convertimos años, normalizamos textos y eliminamos registros incompletos y duplicados. No es un catálogo oficial ni contiene valoraciones de usuarios.”

## Diapositiva 4. Cómo recomienda · 0:45
**En pantalla:** Géneros + palabras clave → TF-IDF → similitud coseno → ranking.

**Guion:**  
“Cada película se representa mediante sus géneros y palabras clave. TF-IDF transforma esos términos en vectores y la similitud coseno mide qué tan cercanos son. Luego excluimos la película de referencia, aplicamos los filtros y ordenamos las alternativas. Es recomendación basada en contenido, no filtrado colaborativo ni una predicción de gustos personales.”

## Diapositiva 5. Demostración · 2:00
**En pantalla:** Selector, filtros, tarjetas, gráfico y tabla.

**Guion:**  
“Voy a seleccionar Toy Story como referencia. Primero vemos los resultados iniciales. Ahora filtro por animación y ajusto el rango de años. Después subo la similitud mínima para exigir más coincidencia y cambio la cantidad de resultados.  
Como vemos, las recomendaciones se actualizan. También cambia el gráfico, que ordena las películas por coincidencia, y la tabla muestra el detalle de año y géneros.  
El porcentaje representa similitud entre los metadatos disponibles. No es una nota de calidad ni una probabilidad de que a una persona le guste la película.”

## Diapositiva 6. IA generativa y verificación · 0:30
**En pantalla:** Vibe Coding · tres prompts documentados · revisión humana · 8 pruebas aprobadas en CI.

**Guion:**  
“Usamos IA generativa como apoyo de Vibe Coding para proponer estructura, código y pruebas. Documentamos tres prompts y revisamos la lógica. GitHub Actions ejecutó ocho pruebas automatizadas con resultado aprobado. La IA no genera las recomendaciones: estas se calculan con TF-IDF y similitud coseno.”

## Diapositiva 7. Aprendizajes y cierre · 0:25
**En pantalla:** Datos limpios · recomendación explicable · límites conocidos.

**Guion:**  
“Aprendimos a integrar Pandas, un método de recomendación explicable y una aplicación interactiva. También reconocemos sus límites: el resultado depende de las etiquetas y no incorpora preferencias reales de usuarios. Gracias.”

## Orden de la demostración

1. Seleccionar Toy Story.
2. Mostrar los resultados iniciales.
3. Elegir un género.
4. Cambiar el rango de años.
5. Subir la similitud mínima.
6. Señalar cómo cambian las tarjetas, el gráfico y la tabla.

**Consejo de tiempo:** no leer la diapositiva. Explicar el flujo mientras se manipulan los controles. Si la demo se extiende, acortar el cierre, no la explicación del método.
