import html

import plotly.express as px
import streamlit as st

from src.data import load_movies
from src.recommender import ContentRecommender


st.set_page_config(
    page_title="CinemaMatch | Descubre tu próxima película",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Identidad visual y estilos responsive de CinemaMatch.
st.markdown(
    """
    <style>
    :root {
        color-scheme: dark;
        --cm-bg: #0b0c10;
        --cm-panel: #14161d;
        --cm-panel-soft: #191b23;
        --cm-border: #2b2e38;
        --cm-text: #f5f5f7;
        --cm-muted: #a6a8b2;
        --cm-gold: #e5b75b;
        --cm-red: #c94b5b;
    }

    html, body, .stApp, [data-testid="stAppViewContainer"],
    [data-testid="stMain"], [data-testid="stMainBlockContainer"] {
        background: var(--cm-bg) !important;
        color: var(--cm-text) !important;
        font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }

    /* Conserva el control nativo para abrir y cerrar la barra lateral. */
    [data-testid="stHeader"] {
        display: flex !important;
        visibility: visible !important;
        background: var(--cm-bg) !important;
        height: 2.5rem !important;
        min-height: 2.5rem !important;
        z-index: 1000;
    }
    [data-testid="stToolbar"] {
        visibility: visible !important;
    }
    #MainMenu, footer {
        visibility: hidden;
    }
    [data-testid="stMainBlockContainer"] {
        max-width: 1500px;
        padding: .9rem clamp(1rem, 3vw, 3rem) 3rem;
    }

    [data-testid="stSidebar"] {
        background: #111319 !important;
        border-right: 1px solid var(--cm-border);
        min-width: 285px;
        max-width: 285px;
    }
    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.4rem;
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] *,
    [data-testid="stSidebar"] [data-testid="stWidgetLabel"] *,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] *,
    [data-testid="stSidebar"] p {
        color: var(--cm-text) !important;
    }
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] * {
        color: var(--cm-muted) !important;
    }
    /* Campos desplegables claros para que los títulos se lean en negro. */
    [data-testid="stSidebar"] [data-baseweb="select"] > div {
        background: #ffffff !important;
        border: 1px solid #d1d5db !important;
        border-radius: 9px !important;
    }
    [data-testid="stSidebar"] [data-baseweb="select"] input,
    [data-testid="stSidebar"] [data-baseweb="select"] > div > div,
    [data-testid="stSidebar"] [data-baseweb="select"] > div > div > div,
    [data-testid="stSidebar"] [data-baseweb="select"] span {
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
    }
    [data-testid="stSidebar"] [data-baseweb="select"] svg {
        color: #111827 !important;
        fill: #111827 !important;
    }
    [data-testid="stSidebar"] [data-baseweb="tag"] {
        background: rgba(201, 75, 91, .2) !important;
        border: 1px solid rgba(201, 75, 91, .45);
    }
    [data-testid="stSidebar"] [data-baseweb="tag"] * {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
    }
    /* El menú de opciones también usa fondo blanco y texto negro. */
    [role="listbox"], [role="option"] {
        background: #ffffff !important;
        color: #111827 !important;
    }
    [role="option"] * {
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
    }
    [role="option"]:hover,
    [role="option"][aria-selected="true"] {
        background: #e5e7eb !important;
    }
    [data-testid="stSlider"] label,
    [data-testid="stSlider"] [data-testid="stTickBarMin"],
    [data-testid="stSlider"] [data-testid="stTickBarMax"] {
        color: var(--cm-text) !important;
    }
    [data-testid="stSlider"] [data-baseweb="slider"] div[role="slider"] {
        background: var(--cm-gold) !important;
        border-color: var(--cm-gold) !important;
    }

    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] *,
    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] *,
    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] * {
        color: var(--cm-text);
    }
    [data-testid="stCaptionContainer"] *,
    .muted-copy {
        color: var(--cm-muted) !important;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] > button {
        min-height: 2rem;
        padding: .25rem .45rem;
        border: 1px solid #555966;
        border-radius: 8px;
        background: #1b1e27;
        color: #f5f5f7 !important;
        font-size: .72rem;
        font-weight: 700;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] > button:hover {
        border-color: var(--cm-gold);
        color: var(--cm-gold) !important;
        background: #242630;
    }

    .cm-topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        padding: .65rem 0 1.1rem;
        margin-top: .25rem;
        margin-bottom: 1.1rem;
        border-bottom: 1px solid var(--cm-border);
    }
    .cm-brand {
        display: flex;
        align-items: center;
        gap: .65rem;
        color: #fff;
        font-size: 1.05rem;
        font-weight: 850;
        letter-spacing: .12em;
    }
    .cm-brand-mark {
        display: grid;
        place-items: center;
        width: 36px;
        height: 36px;
        border-radius: 10px;
        color: #15110a;
        background: linear-gradient(145deg, #f0cd7b, #c78e35);
        font-size: 1.05rem;
        letter-spacing: 0;
    }
    .cm-brand span span {
        color: var(--cm-gold);
    }
    .cm-topbar-note {
        color: var(--cm-muted);
        font-size: .7rem;
        font-weight: 750;
        letter-spacing: .16em;
        text-transform: uppercase;
    }
    .cm-hero {
        display: flex;
        align-items: flex-end;
        justify-content: space-between;
        gap: 1.5rem;
        padding: 1.1rem 0 1.65rem;
    }
    .cm-eyebrow {
        color: var(--cm-gold);
        font-size: .7rem;
        font-weight: 800;
        letter-spacing: .19em;
        text-transform: uppercase;
        margin-bottom: .65rem;
    }
    .cm-hero h1 {
        color: #fff;
        font-size: clamp(2rem, 4vw, 3.35rem);
        font-weight: 850;
        line-height: 1.04;
        letter-spacing: -.045em;
        margin: 0 0 .75rem;
    }
    .cm-hero h1 em {
        color: var(--cm-gold);
        font-style: normal;
    }
    .cm-hero p {
        max-width: 680px;
        color: #b9bbc4;
        font-size: 1rem;
        line-height: 1.65;
        margin: 0;
    }
    .cm-catalog-count {
        flex: 0 0 auto;
        text-align: right;
        padding: .8rem 1rem;
        border: 1px solid var(--cm-border);
        border-radius: 12px;
        background: linear-gradient(145deg, #191b22, #111319);
    }
    .cm-catalog-count strong {
        display: block;
        color: var(--cm-gold);
        font-size: 1.7rem;
        line-height: 1.1;
    }
    .cm-catalog-count span {
        color: var(--cm-muted);
        font-size: .62rem;
        font-weight: 750;
        letter-spacing: .12em;
    }
    .cm-section-heading {
        display: flex;
        align-items: flex-end;
        justify-content: space-between;
        gap: 1rem;
        margin: 1.25rem 0 .85rem;
    }
    .cm-section-heading h2 {
        color: #fff;
        font-size: 1.35rem;
        font-weight: 800;
        letter-spacing: -.025em;
        margin: .15rem 0 0;
    }
    .cm-section-heading p {
        color: var(--cm-muted);
        font-size: .82rem;
        margin: .25rem 0 0;
    }
    .cm-section-tag {
        color: var(--cm-gold);
        font-size: .65rem;
        font-weight: 800;
        letter-spacing: .15em;
        text-transform: uppercase;
    }
    .cm-selected-title {
        color: #fff;
        font-size: 1.8rem;
        font-weight: 850;
        letter-spacing: -.035em;
        margin: .25rem 0 .35rem;
    }
    .cm-meta-line {
        color: var(--cm-muted);
        font-size: .86rem;
        line-height: 1.6;
    }
    .cm-pill {
        display: inline-block;
        margin: .55rem .35rem 0 0;
        padding: .28rem .58rem;
        border: 1px solid #3a3d47;
        border-radius: 999px;
        background: #1b1e26;
        color: #e9e9ed;
        font-size: .68rem;
        font-weight: 650;
    }
    .cm-card-title {
        color: #fff;
        font-size: 1.08rem;
        font-weight: 800;
        line-height: 1.25;
        margin: .45rem 0 .25rem;
    }
    .cm-card-meta {
        min-height: 2.4rem;
        color: var(--cm-muted);
        font-size: .76rem;
        line-height: 1.5;
    }
    .cm-match-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: .5rem;
        margin-top: .75rem;
        color: #d9dbe1;
        font-size: .72rem;
        font-weight: 750;
        letter-spacing: .04em;
        text-transform: uppercase;
    }
    .cm-match-value {
        color: var(--cm-gold);
        font-size: .9rem;
        font-weight: 850;
    }
    .cm-footer {
        border-top: 1px solid var(--cm-border);
        margin-top: 2rem;
        padding-top: 1rem;
        color: #858894;
        font-size: .72rem;
        line-height: 1.6;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: linear-gradient(150deg, #191b23 0%, #12141a 100%) !important;
        border: 1px solid #30333e !important;
        border-radius: 15px !important;
        padding: .35rem;
    }
    [data-testid="stImage"] {
        overflow: hidden;
        border-radius: 10px;
    }
    [data-testid="stImage"] img {
        width: 100%;
        aspect-ratio: 2 / 3;
        object-fit: cover;
        border-radius: 10px;
    }
    [data-testid="stMetric"] {
        background: #1b1e27;
        border: 1px solid #30343f;
        border-radius: 11px;
        padding: .8rem;
    }
    [data-testid="stMetricLabel"] *,
    [data-testid="stMetricValue"] * {
        color: #f5f5f7 !important;
    }
    [data-testid="stProgress"] > div {
        background: #30333d !important;
        border-radius: 99px;
    }
    [data-testid="stProgress"] > div > div {
        background: linear-gradient(90deg, #bd4655, #e5b75b) !important;
        border-radius: 99px;
    }
    [data-testid="stMain"] [data-testid="stButton"] > button {
        min-height: 2.35rem;
        border: 1px solid #e5b75b !important;
        border-radius: 9px !important;
        background: #e5b75b !important;
        color: #17130b !important;
        font-weight: 800 !important;
    }
    [data-testid="stMain"] [data-testid="stButton"] > button:hover {
        border-color: #f4d38d !important;
        background: #f4d38d !important;
        color: #17130b !important;
    }
    .stDataFrame, [data-testid="stDataFrame"] {
        border: 1px solid #30343f;
        border-radius: 12px;
        overflow: hidden;
    }
    .stPlotlyChart {
        border: 1px solid #30343f;
        border-radius: 12px;
        background: #14161d;
        padding: .4rem;
    }

    @media (max-width: 760px) {
        [data-testid="stSidebar"] {
            min-width: 0;
            max-width: 100%;
        }
        [data-testid="stMainBlockContainer"] {
            padding: 1.25rem .85rem 2rem;
        }
        .cm-topbar-note, .cm-catalog-count {
            display: none;
        }
        .cm-hero {
            display: block;
            padding-top: .5rem;
        }
        .cm-hero h1 {
            font-size: 2.15rem;
        }
        .cm-section-heading {
            align-items: flex-start;
            flex-direction: column;
        }
        [data-testid="stMain"] .stHorizontalBlock {
            flex-wrap: wrap;
            gap: .8rem;
        }
        [data-testid="stMain"] .stHorizontalBlock > div {
            min-width: min(100%, 220px);
            flex: 1 1 220px;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# Carga el catálogo y prepara el recomendador una sola vez por sesión de caché.
@st.cache_data
def get_movies():
    return load_movies()


@st.cache_resource
def get_recommender():
    return ContentRecommender(get_movies())


def select_featured_movie(title):
    st.session_state["reference_movie"] = title


try:
    movies = get_movies()
    recommender = get_recommender()
except (OSError, ValueError) as error:
    st.error(f"No fue posible cargar el catálogo: {error}")
    st.stop()


# Los filtros conservan el mismo comportamiento del recomendador original.
genres_available = sorted(
    {genre for value in movies["genres"] for genre in value.split("|")}
)
year_min = int(movies["year"].min())
year_max = int(movies["year"].max())

with st.sidebar:
    st.markdown(
        """
        <div class="cm-brand">
            <div class="cm-brand-mark">▶</div>
            <span>CINEMA<span>MATCH</span></span>
        </div>
        <div class="cm-eyebrow" style="margin-top:1.5rem;">Tu espacio de descubrimiento</div>
        <div style="color:#a6a8b2;font-size:.82rem;line-height:1.55;margin-bottom:1.25rem;">
            Ajusta los filtros y encuentra películas con contenido similar a tus favoritas.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("#### 01 · Película de referencia")
    selected_title = st.selectbox(
        "Una película que te gusta",
        options=movies["title"].tolist(),
        index=None,
        key="reference_movie",
        placeholder="Selecciona una película",
        help="Elige una película como punto de partida. Puedes dejar este campo vacío.",
        label_visibility="collapsed",
    )
    st.markdown("#### 02 · Tus géneros")
    selected_genres = st.multiselect(
        "Géneros que te interesan",
        options=genres_available,
        default=[],
        key="genre_filter",
        help="Este filtro es opcional. Puedes quitar los géneros seleccionados y dejarlo vacío.",
        label_visibility="collapsed",
        placeholder="Todos los géneros",
    )
    st.markdown("#### 03 · Época")
    selected_years = st.slider(
        "Año de estreno",
        min_value=year_min,
        max_value=year_max,
        value=(1990, year_max),
        label_visibility="collapsed",
    )
    st.markdown("#### 04 · Nivel de parecido")
    minimum_similarity = st.slider(
        "Parecido mínimo",
        min_value=0.0,
        max_value=1.0,
        value=0.05,
        step=0.05,
        format="%.2f",
        help="Un valor mayor exige más coincidencia entre géneros y palabras clave.",
        label_visibility="collapsed",
    )
    st.markdown("#### 05 · Cantidad de resultados")
    result_limit = st.slider(
        "Cantidad de recomendaciones",
        min_value=3,
        max_value=10,
        value=6,
        step=1,
        label_visibility="collapsed",
    )
    st.markdown(
        f"""
        <div style="border-top:1px solid #30333e;margin-top:1.3rem;padding-top:1rem;
                    color:#858894;font-size:.7rem;line-height:1.6;">
            CATÁLOGO DISPONIBLE<br>
            <strong style="color:#e5b75b;font-size:1rem;">{len(movies)} películas</strong><br>
            Tus filtros se aplican al instante.
        </div>
        """,
        unsafe_allow_html=True,
    )


# Cabecera principal de la aplicación.
st.markdown(
    f"""
    <div class="cm-topbar">
        <div class="cm-brand">
            <div class="cm-brand-mark">▶</div>
            <span>CINEMA<span>MATCH</span></span>
        </div>
        <div class="cm-topbar-note">Descubre · Explora · Disfruta</div>
    </div>
    <div class="cm-hero">
        <div>
            <div class="cm-eyebrow">Tu próxima historia comienza aquí</div>
            <h1>Encuentra tu próxima <em>película.</em></h1>
            <p>Elige un título que te guste y descubre nuevas películas que comparten sus géneros y temas. Personaliza la búsqueda a tu manera.</p>
        </div>
        <div class="cm-catalog-count">
            <strong>{len(movies)}</strong>
            <span>TÍTULOS PARA DESCUBRIR</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# Si aún no se ha elegido una referencia, muestra una galería inicial del catálogo.
if selected_title is None:
    st.markdown(
        """
        <div class="cm-section-heading">
            <div>
                <div class="cm-section-tag">Empieza a descubrir</div>
                <h2>Películas para explorar</h2>
                <p>Elige una de estas películas para comenzar a recibir recomendaciones.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    featured_titles = [
        "Toy Story",
        "Interstellar",
        "The Dark Knight",
        "Coco",
        "Dune",
        "Parasite",
    ]
    featured_movies = (
        movies.set_index("title")
        .reindex(featured_titles)
        .dropna(subset=["movie_id"])
        .reset_index()
    )
    featured_columns = st.columns(len(featured_movies), gap="small")

    for column, movie in zip(featured_columns, featured_movies.itertuples(index=False)):
        with column:
            with st.container(border=True):
                st.image(movie.poster_url, use_container_width=True)
                st.markdown(
                    f'<div class="cm-card-title">{html.escape(str(movie.title))}</div>',
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<div class="cm-card-meta">{int(movie.year)} &nbsp;·&nbsp; '
                    f'{html.escape(str(movie.genres).replace("|", " · "))}</div>',
                    unsafe_allow_html=True,
                )
                st.button(
                    "Elegir película",
                    key=f"featured_movie_{movie.movie_id}",
                    on_click=select_featured_movie,
                    args=(movie.title,),
                    use_container_width=True,
                )

    st.caption(
        "Estas películas son una muestra del catálogo. También puedes elegir cualquier otro título desde el selector."
    )
    st.stop()

reference = movies.loc[movies["title"] == selected_title].iloc[0]
recommendations = recommender.recommend(
    title=selected_title,
    genres=selected_genres,
    min_year=selected_years[0],
    max_year=selected_years[1],
    min_similarity=minimum_similarity,
    limit=result_limit,
)


# Presenta la película elegida y un resumen del catálogo filtrado.
st.markdown(
    """
    <div class="cm-section-heading">
        <div>
            <div class="cm-section-tag">Tu selección</div>
            <h2>Tu punto de partida</h2>
            <p>La película que utilizaremos para encontrar títulos similares.</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.container(border=True):
    reference_col, details_col = st.columns([0.85, 2.4], gap="large")
    with reference_col:
        st.image(reference["poster_url"], use_container_width=True)
    with details_col:
        st.markdown(
            f'<div class="cm-selected-title">{html.escape(str(reference["title"]))}</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="cm-meta-line">{int(reference["year"])} &nbsp;·&nbsp; '
            f'{html.escape(str(reference["genres"]).replace("|", " · "))}</div>',
            unsafe_allow_html=True,
        )
        for genre in str(reference["genres"]).split("|"):
            st.markdown(
                f'<span class="cm-pill">{html.escape(genre)}</span>',
                unsafe_allow_html=True,
            )
        st.write("")
        metric_one, metric_two, metric_three = st.columns(3)
        metric_one.metric("Películas en catálogo", len(movies))
        metric_two.metric("Géneros disponibles", len(genres_available))
        metric_three.metric("Coincidencias", len(recommendations))


# Muestra las recomendaciones en tarjetas con póster, metadatos y nivel de similitud.
st.markdown(
    f"""
    <div class="cm-section-heading">
        <div>
            <div class="cm-section-tag">Selección para ti</div>
            <h2>Películas que podrían gustarte</h2>
            <p>{len(recommendations)} resultados según la película elegida y los filtros aplicados.</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

if recommendations.empty:
    st.info(
        "No encontramos coincidencias con estos filtros. "
        "Prueba ampliar el rango de años o reducir el parecido mínimo."
    )
else:
    cards = st.columns(3, gap="medium")

    for index, movie in enumerate(recommendations.itertuples()):
        with cards[index % 3]:
            with st.container(border=True):
                st.image(movie.poster_url, use_container_width=True)
                st.markdown(
                    f'<div class="cm-card-title">{html.escape(str(movie.title))}</div>',
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<div class="cm-card-meta">{int(movie.year)} &nbsp;·&nbsp; '
                    f'{html.escape(str(movie.genres).replace("|", " · "))}</div>',
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<div class="cm-match-row"><span>Coincidencia</span>'
                    f'<span class="cm-match-value">{movie.similarity_pct:.1f}%</span></div>',
                    unsafe_allow_html=True,
                )
                st.progress(min(float(movie.similarity), 1.0), text=None)


# Compara visualmente la similitud de las recomendaciones.
# Los datos completos de cada película ya se muestran en sus tarjetas.
if not recommendations.empty:
    st.markdown(
        """
        <div class="cm-section-heading">
            <div>
                <div class="cm-section-tag">Comparación de resultados</div>
                <h2>Similitud entre películas</h2>
                <p>Las barras más largas indican una mayor coincidencia de contenido con tu película de referencia.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    chart_data = recommendations.sort_values("similarity_pct", ascending=True)
    figure = px.bar(
        chart_data,
        x="similarity_pct",
        y="title",
        orientation="h",
        labels={"similarity_pct": "Coincidencia (%)", "title": "Película"},
        text="similarity_pct",
    )
    figure.update_traces(
        marker_color="#e5b75b",
        marker_line_color="#f2d28c",
        marker_line_width=0.5,
        texttemplate="%{text:.1f}%",
        textposition="outside",
        cliponaxis=False,
        hovertemplate="<b>%{y}</b><br>Coincidencia: %{x:.1f}%<extra></extra>",
    )
    max_value = float(chart_data["similarity_pct"].max())
    figure.update_layout(
        template="plotly_dark",
        paper_bgcolor="#14161d",
        plot_bgcolor="#14161d",
        font=dict(family="Inter, sans-serif", color="#e9e9ed", size=12),
        margin=dict(l=18, r=58, t=18, b=42),
        showlegend=False,
        height=max(340, 58 * len(chart_data)),
        xaxis=dict(
            title="Coincidencia (%)",
            range=[0, max(20, min(110, max_value + 12))],
            gridcolor="#30333e",
            zerolinecolor="#444854",
            tickfont=dict(color="#b8bbc5"),
            title_font=dict(color="#b8bbc5"),
        ),
        yaxis=dict(
            title=None,
            gridcolor="rgba(0,0,0,0)",
            tickfont=dict(color="#f1f1f4", size=13),
            automargin=True,
        ),
    )

    with st.container(border=True):
        st.plotly_chart(
            figure,
            use_container_width=True,
            config={"displayModeBar": False},
        )
        st.caption(
            "La coincidencia mide similitud entre géneros y palabras clave. "
            "No representa una probabilidad de que la película te guste."
        )


st.markdown(
    """
    <div class="cm-footer">
        CINEMAMATCH &nbsp;·&nbsp; RECOMENDACIONES BASADAS EN CONTENIDO<br>
        La coincidencia compara géneros y palabras clave del catálogo. No representa una calificación,
        una probabilidad de gusto personal ni una opinión crítica.
    </div>
    """,
    unsafe_allow_html=True,
)
