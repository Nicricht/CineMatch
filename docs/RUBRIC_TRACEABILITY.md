# Trazabilidad de la rúbrica

La pauta define diez criterios con igual ponderación. Esta matriz conecta cada criterio con evidencia concreta del proyecto.

| Criterio | Evidencia | Qué debe comprobarse |
|---|---|---|
| Problema y persona usuaria | Ficha del proyecto | Problema acotado y usuario identificable. |
| Datos y limpieza con Pandas | `data/raw/movies.csv`, `src/data.py` | Más de 30 registros, limpieza y transformación reproducible. |
| Funcionamiento | `app.py`, `README.md` | La aplicación inicia y permite completar el flujo sin errores. |
| Interactividad | Controles de `app.py` | Selector, multiselect y sliders modifican resultados. |
| Visualización | Gráfico Plotly y tabla Streamlit | Ambas salidas reflejan los filtros elegidos. |
| Uso de IA generativa | `docs/METHODOLOGY.md` | Explicar Vibe Coding y revisión humana. |
| Prompts documentados | `docs/PROMPTS.md` | Al menos tres prompts completos, copiados tal cual. |
| Calidad del código | Módulos `src/`, `tests/`, CI | Código separado, ejecutable y probado. |
| Uso responsable | Ficha, metodología y datos | Declarar procedencia, limitaciones y ausencia de datos personales reales. |
| Presentación | `docs/PRESENTATION.md` | Presentación de cinco minutos con demo y aprendizajes. |

## Estado y cierre

La estructura y la evidencia documental están incorporadas en la rama de trabajo. El criterio de funcionamiento no se considera cerrado hasta ejecutar la app en navegador. Antes de entregar también se debe publicar en Streamlit Community Cloud o adjuntar tres capturas reales de su uso, según la pauta.