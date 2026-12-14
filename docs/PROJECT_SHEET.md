# CinemaMatch | Ficha del proyecto
**C&P 3 · Proyecto final · 14 de diciembre de 2026**

**Problema y usuario.** Una persona que quiere ver una película y recuerda un título que le gustó puede descubrir alternativas similares sin recorrer listas extensas.

**Datos y solución.** Catálogo propio, preparado con apoyo de IA, de 100 películas reales (1972–2024), con ID, título, año, géneros, palabras clave y URL de póster de TMDb. No es un catálogo oficial ni contiene valoraciones de usuarios. Pandas valida columnas, convierte tipos, descarta incompletos y duplicados, normaliza texto y combina géneros y palabras clave. TF-IDF y similitud coseno ordenan las recomendaciones. Streamlit ofrece cinco controles, tarjetas y gráfico dinámico.

**IA generativa (Vibe Coding).** Se guio a ChatGPT mediante instrucciones sobre código, datos, diseño y restricciones. Durante la revisión en navegador se detectaron problemas de contraste, un argumento incompatible de Streamlit, una tabla redundante y selectores que debían quedar vacíos. Se solicitaron y aplicaron correcciones, se revisó el catálogo y se ejecutó CI. No hay un modelo generativo conectado a la app.

**Prompts registrados.** Los tres textos siguientes se reproducen sin cambios desde el registro previo del repositorio. Su envío original no se pudo contrastar de forma independiente; el anexo incluye además instrucciones reales de la conversación de desarrollo.

1. Actúa como especialista en Python y análisis de datos. Construye una función con Pandas que cargue un CSV de películas con identificador, título, año, géneros y palabras clave. Valida las columnas, convierte los campos numéricos, elimina filas incompletas y duplicados, normaliza los textos y crea una columna de contenido combinando géneros y palabras clave. Usa funciones pequeñas, maneja errores de forma explícita y entrega código fácil de probar. No inventes datos ni afirmes que una limpieza se ejecutó si no se ha comprobado.
2. Actúa como ingeniero de Machine Learning especializado en sistemas de recomendación. Implementa un recomendador de películas basado en contenido usando TfidfVectorizer y similitud coseno de scikit-learn. Debe recibir un título de referencia, excluirlo de los resultados, permitir filtros por género y rango de años, aceptar un umbral mínimo de similitud y devolver resultados ordenados con un máximo configurable. No uses APIs externas, no afirmes que el sistema conoce gustos personales y explica las limitaciones del método.
3. Actúa como desarrollador senior de Python y Streamlit y como especialista QA. Construye una interfaz en español, limpia y profesional, con selector de película, filtros de género y año, umbral de similitud y cantidad de resultados. Muestra recomendaciones en tarjetas, un gráfico y una tabla que cambien con los controles. Separa la lógica de datos y recomendaciones de la interfaz. Añade pruebas para la limpieza, exclusión de la película de referencia, orden y filtros. No muestres comentarios internos de desarrollo en la interfaz ni declares pruebas aprobadas sin ejecutarlas.

**Verificación y aprendizajes.** CI aprobó la versión de código `d9fcdbc`; el repositorio contiene ocho funciones de prueba para datos, recomendador e inicio de Streamlit. La revisión final en navegador se documentó con tres capturas: pantalla inicial del catálogo y dos escenarios distintos (Interstellar/Sci-Fi y Toy Story/Animation). El video de demostración se grabó y compartió en Drive. La coincidencia no es una probabilidad de gusto personal. Aprendimos a integrar Pandas, representación de texto y visualización, y a revisar las propuestas de IA.

**Evidencias:** [Carpeta de entrega en Drive](https://drive.google.com/drive/folders/1mSVSPb0mdIFa7nurfVf6NyzyhYEGlJAe) · [Video](https://drive.google.com/file/d/1wXqgLbH6d9bch1-kJccNFmN-u7rHCVK8/view).

**Código y anexo:** [Repositorio](https://github.com/Nicricht/CineMatch/tree/feature/cinematch-mvp) · [Prompts y revisión](PROMPTS.md).
