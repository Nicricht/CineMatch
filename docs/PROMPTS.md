# Prompts utilizados durante el desarrollo

Los siguientes prompts guiaron tareas concretas del proyecto. Se conservan completos para transparentar el uso de IA generativa y facilitar su explicación.

## Prompt 1: preparación y limpieza de datos

> Actúa como especialista en Python y análisis de datos. Construye una función con Pandas que cargue un CSV de películas con identificador, título, año, géneros y palabras clave. Valida las columnas, convierte los campos numéricos, elimina filas incompletas y duplicados, normaliza los textos y crea una columna de contenido combinando géneros y palabras clave. Usa funciones pequeñas, maneja errores de forma explícita y entrega código fácil de probar. No inventes datos ni afirmes que una limpieza se ejecutó si no se ha comprobado.

## Prompt 2: recomendador basado en contenido

> Actúa como ingeniero de Machine Learning especializado en sistemas de recomendación. Implementa un recomendador de películas basado en contenido usando TfidfVectorizer y similitud coseno de scikit-learn. Debe recibir un título de referencia, excluirlo de los resultados, permitir filtros por género y rango de años, aceptar un umbral mínimo de similitud y devolver resultados ordenados con un máximo configurable. No uses APIs externas, no afirmes que el sistema conoce gustos personales y explica las limitaciones del método.

## Prompt 3: aplicación, experiencia de usuario y pruebas

> Actúa como desarrollador senior de Python y Streamlit y como especialista QA. Construye una interfaz en español, limpia y profesional, con selector de película, filtros de género y año, umbral de similitud y cantidad de resultados. Muestra recomendaciones en tarjetas, un gráfico y una tabla que cambien con los controles. Separa la lógica de datos y recomendaciones de la interfaz. Añade pruebas para la limpieza, exclusión de la película de referencia, orden y filtros. No muestres comentarios internos de desarrollo en la interfaz ni declares pruebas aprobadas sin ejecutarlas.

## Verificación humana

La IA generativa puede proponer código, pero no garantiza que sea correcto. Se revisaron las columnas del dataset, se definieron las reglas de limpieza, se comprobaron los filtros y se prepararon pruebas automatizadas. La interfaz debe validarse manualmente en navegador y los resultados deben interpretarse como similitud de metadatos.