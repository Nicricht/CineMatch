# Ficha del proyecto: CinemaMatch

**Problema y persona usuaria**

Elegir una película puede tomar tiempo cuando una persona no sabe qué ver. CinemaMatch está dirigido a quienes recuerdan una película que les gustó y quieren descubrir alternativas con géneros y temas similares.

**Solución**

Aplicación web interactiva que recibe una película de referencia y devuelve recomendaciones ordenadas por similitud de contenido. Permite filtrar por género, año, similitud mínima y cantidad de resultados.

**Datos utilizados**

Se utiliza un conjunto de elaboración propia de 64 películas reales, con título, año, géneros y palabras clave. Los atributos temáticos fueron curados manualmente para la demostración. No es un catálogo oficial ni contiene valoraciones o datos personales. La limpieza se realiza con Pandas: validación de columnas, conversión de tipos, eliminación de filas incompletas y duplicados, normalización de texto y creación de atributos de contenido.

**Método**

Se construye un recomendador basado en contenido. TF-IDF representa los géneros y palabras clave como vectores; la similitud coseno calcula cercanía entre películas. Los filtros de la interfaz permiten ajustar los resultados.

**Uso de IA generativa**

Se aplicó Vibe Coding para apoyar el diseño de módulos, la implementación del procesamiento de datos, el recomendador, la interfaz, las pruebas y la documentación. Los tres prompts utilizados se copian literalmente en `docs/PROMPTS.md`. El código se revisó y se añadieron pruebas para verificar limpieza, filtros y orden de recomendaciones.

**Qué se verificó**

Se comprueba que el catálogo tenga al menos 30 registros, que no existan identificadores ni títulos duplicados, que las recomendaciones excluyan la película de referencia, estén ordenadas por similitud y respeten los filtros de año y género. La interfaz debe probarse en navegador antes de la entrega final.

**Qué aprendimos**

Pandas permite transformar datos antes de visualizarlos; TF-IDF y similitud coseno permiten construir una recomendación basada en atributos; Streamlit facilita crear controles y visualizaciones sin separar frontend y backend. También aprendimos que una recomendación basada en metadatos no equivale a conocer los gustos de una persona y que la IA generativa requiere revisión humana.