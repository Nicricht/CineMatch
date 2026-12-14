# Presentación CinemaMatch: cinco minutos

## Diapositiva 1. CinemaMatch
**En pantalla:** CinemaMatch · Recomendador de películas basado en contenido.

**Guion (20 segundos):**  
“Presento CinemaMatch, una aplicación que ayuda a descubrir películas a partir de otra que la persona ya conoce. La idea es reducir el tiempo de búsqueda y entregar recomendaciones que se puedan ajustar.”

## Diapositiva 2. Problema y persona usuaria
**En pantalla:** Problema: elegir qué ver puede tomar tiempo. Usuario: persona que conoce una película que le gustó y busca alternativas.

**Guion (40 segundos):**  
“Muchas veces sabemos qué tipo de película queremos, pero no tenemos un título nuevo en mente. El usuario de CinemaMatch parte desde una película conocida y necesita encontrar opciones cercanas sin recorrer listas extensas.”

## Diapositiva 3. Datos y preparación
**En pantalla:** 64 películas · título · año · géneros · palabras clave · Pandas.

**Guion (45 segundos):**  
“Construimos un conjunto de elaboración propia con 64 películas reales. Incluye título, año, géneros y palabras clave seleccionadas para esta demostración. Con Pandas validamos columnas, convertimos los años, normalizamos textos y eliminamos registros incompletos o duplicados. Declaramos que no es un catálogo oficial ni contiene valoraciones de usuarios.”

## Diapositiva 4. Cómo recomienda
**En pantalla:** Géneros + palabras clave → TF-IDF → similitud coseno → ranking.

**Guion (55 segundos):**  
“Cada película se representa mediante sus géneros y palabras clave. TF-IDF transforma esos términos en vectores y la similitud coseno calcula qué tan cercanos son. Después excluimos la película de referencia, aplicamos los filtros y ordenamos las alternativas. Es recomendación basada en contenido, no filtrado colaborativo ni una predicción de gustos personales.”

## Diapositiva 5. Demostración
**En pantalla:** Selector, filtros, tarjetas, gráfico y tabla.

**Guion (2 minutos):**  
“Selecciono Toy Story como referencia. Puedo restringir por género, ajustar el rango de años, exigir una similitud mínima y elegir cuántas alternativas mostrar. Al cambiar los controles, cambian las recomendaciones, el gráfico y la tabla. La aplicación muestra el porcentaje de coincidencia de metadatos. Ese porcentaje no es una nota de calidad ni una probabilidad de que me guste la película.”

## Diapositiva 6. IA generativa y verificación
**En pantalla:** Vibe Coding · tres prompts · revisión humana · pruebas.

**Guion (45 segundos):**  
“Utilizamos IA generativa como apoyo de Vibe Coding para proponer y mejorar partes del código. Documentamos tres prompts completos. No copiamos ciegamente las respuestas: revisamos la lógica y diseñamos pruebas para comprobar limpieza, filtros y orden de resultados.”

## Diapositiva 7. Aprendizajes y cierre
**En pantalla:** Datos limpios · recomendación explicable · límites conocidos.

**Guion (35 segundos):**  
“Aprendimos a integrar Pandas, un método de recomendación y una aplicación interactiva. También identificamos sus límites: las recomendaciones dependen de las etiquetas y no incorporan preferencias reales de usuarios. CinemaMatch entrega una solución pequeña, funcional y explicable. Gracias.”

## Orden de la demo

1. Mostrar la película de referencia.
2. Cambiar el género.
3. Modificar el rango de años.
4. Aumentar la similitud mínima.
5. Mostrar cómo se actualizan tarjetas, gráfico y tabla.

Si el tiempo se acorta, priorizar diapositivas 2, 3, 4 y 5.