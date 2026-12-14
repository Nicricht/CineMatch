# Trazabilidad de la rúbrica

La pauta define diez criterios con igual ponderación. Esta matriz conecta cada criterio con evidencia concreta del proyecto.

| Criterio | Evidencia | Estado comprobado |
|---|---|---|
| Problema y persona usuaria | Ficha del proyecto | Documentado: problema acotado y usuario identificable. |
| Datos y limpieza con Pandas | `data/raw/movies.csv`, `src/data.py` | 64 registros; limpieza y transformación implementadas. |
| Funcionamiento | `app.py`, prueba Streamlit AppTest | La prueba automatizada confirma inicio sin excepciones. Falta revisión visual manual y enlace publicado o tres capturas. |
| Interactividad | Controles de `app.py` | Selector, multiselect y tres sliders implementados; AppTest confirma presencia. |
| Visualización | Gráfico Plotly y tabla Streamlit | Ambas salidas se construyen a partir del conjunto filtrado; falta comprobación visual en navegador. |
| Uso de IA generativa | `docs/METHODOLOGY.md` | Documentado: Vibe Coding como apoyo, con revisión humana. |
| Prompts documentados | `docs/PROMPTS.md` | Tres prompts completos documentados. |
| Calidad del código | Módulos `src/`, `tests/`, CI | Compilación correcta y 8 pruebas aprobadas en GitHub Actions. |
| Uso responsable | Ficha, metodología y datos | Se declara procedencia, limitaciones y ausencia de datos personales reales. |
| Presentación | `docs/PRESENTATION.md` | Guion ajustado a cinco minutos y presentación editable preparada. |

## Cierre de la entrega

El código y los documentos están incorporados en la rama `feature/cinematch-mvp`. Para cerrar el criterio de funcionamiento, aún se debe ejecutar y revisar visualmente la app en navegador. La pauta acepta una app publicada o, si no se publica, tres capturas reales que muestren su uso.
