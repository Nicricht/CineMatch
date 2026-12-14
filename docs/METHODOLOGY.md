# Metodología técnica

## Problema

Una persona recuerda una película que disfrutó, pero no sabe qué otra película elegir. CinemaMatch permite usar ese título como referencia y encontrar alternativas con atributos descriptivos cercanos.

## Preparación de datos

El catálogo de 100 películas reales es de elaboración propia, con apoyo de IA y revisión; contiene seis campos, incluido el enlace de póster de TMDb, que no se usa en la similitud. La carga y limpieza se realizan con Pandas en `src/data.py`. Se validan las columnas, se convierten los campos numéricos, se normalizan textos, se descartan filas incompletas y se eliminan duplicados. Luego se construye una columna de contenido combinando géneros y palabras clave.

## Recomendador basado en contenido

1. Se concatenan los géneros y las palabras clave de cada película.
2. `TfidfVectorizer` convierte los términos en vectores numéricos y pondera su importancia en el catálogo.
3. `cosine_similarity` compara los vectores.
4. Se excluye la película de referencia y se aplican filtros por género, año y similitud mínima.
5. Los resultados se ordenan por similitud y se muestran en la interfaz.

La técnica es un recomendador basado en contenido con representación TF-IDF y similitud coseno. No se entrenó una red neuronal ni se usó un modelo generativo para producir las recomendaciones. Tampoco se usan valoraciones o historiales de usuarios, por lo que no es filtrado colaborativo.

## Uso de IA generativa

La IA generativa se utilizó como apoyo de Vibe Coding para proponer estructura, código, pruebas y documentación. La persona desarrolladora ejecutó y revisó la interfaz, detectó defectos y solicitó correcciones con apoyo de IA; se verificó CI en el commit de código d9fcdbc. Los detalles y los límites de esa verificación se documentan en PROMPTS.md y QA_REPORT.md. Los prompts completos se encuentran en [PROMPTS.md](PROMPTS.md).

## Alcance y limitaciones

La similitud representa coincidencia entre atributos del catálogo, no la probabilidad de que una persona disfrute una película. La calidad depende de la cobertura y consistencia de las etiquetas. Al no contar con evaluaciones de usuarios, no se calcula precisión, recall ni satisfacción real.
