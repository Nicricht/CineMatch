# Prompts utilizados durante el desarrollo

Los tres textos siguientes se reproducen sin cambios desde el registro previo del repositorio. Su envío original no se pudo contrastar de forma independiente; el anexo incluye además instrucciones reales de la conversación de desarrollo.

## Prompt 1: preparación y limpieza de datos

> Actúa como especialista en Python y análisis de datos. Construye una función con Pandas que cargue un CSV de películas con identificador, título, año, géneros y palabras clave. Valida las columnas, convierte los campos numéricos, elimina filas incompletas y duplicados, normaliza los textos y crea una columna de contenido combinando géneros y palabras clave. Usa funciones pequeñas, maneja errores de forma explícita y entrega código fácil de probar. No inventes datos ni afirmes que una limpieza se ejecutó si no se ha comprobado.

## Prompt 2: recomendador basado en contenido

> Actúa como ingeniero de Machine Learning especializado en sistemas de recomendación. Implementa un recomendador de películas basado en contenido usando TfidfVectorizer y similitud coseno de scikit-learn. Debe recibir un título de referencia, excluirlo de los resultados, permitir filtros por género y rango de años, aceptar un umbral mínimo de similitud y devolver resultados ordenados con un máximo configurable. No uses APIs externas, no afirmes que el sistema conoce gustos personales y explica las limitaciones del método.

## Prompt 3: aplicación, experiencia de usuario y pruebas

> Actúa como desarrollador senior de Python y Streamlit y como especialista QA. Construye una interfaz en español, limpia y profesional, con selector de película, filtros de género y año, umbral de similitud y cantidad de resultados. Muestra recomendaciones en tarjetas, un gráfico y una tabla que cambien con los controles. Separa la lógica de datos y recomendaciones de la interfaz. Añade pruebas para la limpieza, exclusión de la película de referencia, orden y filtros. No muestres comentarios internos de desarrollo en la interfaz ni declares pruebas aprobadas sin ejecutarlas.

## Instrucciones reales adicionales (transcripción literal)

Estas tres solicitudes se copiaron de mensajes del usuario durante la revisión de CinemaMatch, sin corregir su redacción. Se incluyen para distinguir evidencia directa de los tres textos previamente registrados.

### A. Contraste y catálogo

> No se ve la palabra en los recuadros, por tanto las palabras deben ser de color negro, por otro lado hay muy pocas peliculas, y en el video para el profe que quiero mostrar por lo menos 2 pciones

Resultado: contraste del selector y ampliación del catálogo de 64 a 100 títulos; se prepararon dos escenarios de demostración.

### B. Simplificación de la experiencia

> No entiedno la finalidad de detalle de resultados=== la tabla se ve fea, como si lo hubiera pegado en algún lugar

Resultado: se retiró la tabla redundante y se priorizaron las tarjetas y el gráfico dinámico.

### C. Selectores opcionales

> Me obliga a elegir opciones aún, el boton que colocaste esta feo, solo haz que cuando borre no haya nada

Resultado: se retiró el botón adicional, se permitió el estado vacío de ambos selectores y se evitó calcular resultados sin película de referencia.

## Revisión humana y correcciones

La persona desarrolladora ejecutó la aplicación, detectó defectos mediante capturas, solicitó correcciones y comprobó resultados durante el desarrollo. Entre las correcciones realizadas están el contraste, la eliminación del argumento no admitido `theme` de `st.dataframe`, la ampliación del catálogo, la simplificación del gráfico y el estado vacío de los filtros. Se corrigió una entrada duplicada durante la ampliación del catálogo. Las modificaciones de código se realizaron con apoyo de IA; no se atribuye a la persona una edición manual de líneas que no esté acreditada. Los cambios manuales iniciales de integración de pósteres se realizaron en `app.py`, `src/data.py` y el recurso de imagen predeterminada; la columna del CSV se completó después con apoyo de IA. La verificación automatizada del commit de código `d9fcdbc` fue exitosa.

La revisión visual final se completó con tres capturas: pantalla inicial y dos búsquedas con películas de referencia distintas. Las capturas se compilaron en un PDF de evidencias y el video de demostración se compartió en Drive: [carpeta de entrega](https://drive.google.com/drive/folders/1mSVSPb0mdIFa7nurfVf6NyzyhYEGlJAe).
