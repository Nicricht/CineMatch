# Trazabilidad de la rúbrica

| Criterio | Evidencia y estado |
|---|---|
| Problema y persona usuaria | Ficha: persona que quiere descubrir películas similares a una conocida. |
| Datos y limpieza con Pandas | CSV final de 100 registros (1972–2024), con seis campos. Pandas valida columnas, convierte tipos, normaliza textos y elimina incompletos y duplicados. |
| Funcionamiento | Aplicación ejecutable desde GitHub Codespaces; CI del commit `d9fcdbc` exitoso. La evidencia final incluye tres capturas en PDF y video en Drive. |
| Interactividad | Cinco controles: selector de referencia, géneros, rango de años, similitud mínima y cantidad de resultados. Se documentan dos escenarios de uso distintos. |
| Visualización | Tarjetas con pósteres y gráfico dinámico Plotly. La tabla se retiró por redundante; la pauta pide gráfico o tabla y se conserva el gráfico. |
| Uso de IA generativa | Vibe Coding documentado. La IA apoyó estructura, código, pruebas y UI; se revisaron resultados y se solicitaron correcciones. No hay un modelo generativo dentro de la app. |
| Prompts documentados | Tres prompts estructurados registrados en `docs/PROMPTS.md` y solicitudes literales adicionales de revisión en el anexo de Drive. Se distingue el registro del repositorio de las transcripciones verificadas de mensajes. |
| Calidad del código | Módulos separados para datos y recomendación, pruebas automatizadas y GitHub Actions. Ocho funciones de prueba identificadas en los archivos de tests. |
| Uso responsable | No se recopilan datos personales ni valoraciones de usuarios. La coincidencia se explica como similitud de metadatos, no probabilidad de gusto. Los pósteres externos requieren Internet. |
| Presentación | Video de demostración grabado y compartido en Drive. La pauta solicita una duración de 3–5 minutos si no se presenta en vivo. |

**Entregables de la pauta:** código, aplicación publicada o tres capturas, ficha de una página con al menos tres prompts literales y presentación en vivo o video de 3–5 minutos. Los documentos y las capturas están organizados en la [carpeta de entrega de Drive](https://drive.google.com/drive/folders/1mSVSPb0mdIFa7nurfVf6NyzyhYEGlJAe).

La pauta tiene diez criterios de igual peso. Esta trazabilidad describe evidencias disponibles y no garantiza una calificación.
