import plotly.express as px
import streamlit as st

from src.data import load_movies
from src.recommender import ContentRecommender

st.set_page_config(
    page_title="CinemaMatch",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    :root { color-scheme: dark; }
    html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background: #10141c;
        color: #f8fafc !important;
    }
    [data-testid="stSidebar"] {
        background: #171d27;
        color: #f8fafc !important;
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] *,
    [data-testid="stSidebar"] [data-testid="stWidgetLabel"] *,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] * {
        color: #f8fafc !important;
    }
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] *,
    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] *,
    [data-testid="stMetricDelta"],
    [data-testid="stMetricDelta"] *,
    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] * {
        color: #f8fafc !important;
    }
    [data-testid="stWidgetLabel"] *,
    [data-testid="stSlider"] label,
    [data-testid="stSlider"] [data-testid="stTickBarMin"],
    [data-testid="stSlider"] [data-testid="stTickBarMax"] {
        color: #f8fafc !important;
    }
    [data-testid="stSidebar"] [data-baseweb="select"] > div {
        background: #f8fafc;
    }
    [data-testid="stSidebar"] [data-baseweb="select"] *,
    [role="listbox"] [role="option"] {
        color: #1f2937 !important;
    }
    [data-testid="stSidebar"] [data-baseweb="tag"] {
        background: #d7aa55;
    }
    [data-testid="stSidebar"] [data-baseweb="tag"] * {
        color: #10141c !important;
    }
    .block-container { max-width: 1180px; padding-top: 2rem; }
    .cinema-kicker { color: #d7aa55; font-size: .78rem; font-weight: 700; letter-spacing: .18em; }
    .cinema-title { font-size: 2.7rem; line-height: 1.08; font-weight: 750; color: #fff; margin: .35rem 0; }
    .cinema-subtitle { color: #d5dce6; font-size: 1.05rem; max-width: 760px; }
    .cinema-note { color: #cbd5e1; font-size: .9rem; margin-top: .6rem; }
    div[data-testid="stMetric"] {
        background: #1a2230;
        border: 1px solid #2c3748;
        padding: 14px;
        border-radius: 12px;
        color: #f8fafc !important;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-color: #303b4c;
        border-radius: 12px;
        background: #171e29;
    }
    .stButton button { border-radius: 8px; }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def get_movies():
    return load_movies()


@st.cache_resource
def get_recommender():
    return ContentRecommender(get_movies())


try:
    movies = get_movies()
    recommender = get_recommender()
except (OSError, ValueError) as error:
    st.error(f"No fue posible cargar el catálogo: {error}")
    st.stop()

st.markdown('<div class="cinema-kicker">DESCUBRIMIENTO DE PELÍCULAS</div>', unsafe_allow_html=True)
st.markdown('<div class="cinema-title">Tu próxima película empieza aquí.</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="cinema-subtitle">Selecciona una película que te guste y descubre otras con géneros y temas similares. Puedes afinar los resultados según tus preferencias.</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="cinema-note">Las sugerencias se calculan a partir de la película elegida y los filtros que configures. CinemaMatch no utiliza todavía un historial personal.</div>',
    unsafe_allow_html=True,
)

genres_available = sorted(
    {genre for value in movies["genres"] for genre in value.split("|")}
)
year_min = int(movies["year"].min())
year_max = int(movies["year"].max())

with st.sidebar:
    st.markdown("## Explorar")
    st.caption("1. Elige una película que te guste. 2. Ajusta los filtros. 3. Descubre títulos similares.")
    selected_title = st.selectbox(
        "Una película que te gusta",
        options=movies["title"].tolist(),
        index=movies["title"].tolist().index("Toy Story"),
        help="Usaremos esta película como punto de partida para encontrar otras parecidas.",
    )
    selected_genres = st.multiselect(
        "Géneros que te interesan",
        options=genres_available,
        default=[],
        help="Si seleccionas varios, se mostrarán películas que coincidan con al menos uno.",
    )
    selected_years = st.slider(
        "Año de estreno",
        min_value=year_min,
        max_value=year_max,
        value=(1990, year_max),
    )
    minimum_similarity = st.slider(
        "Parecido mínimo",
        min_value=0.0,
        max_value=1.0,
        value=0.05,
        step=0.05,
        format="%.2f",
        help="Un valor mayor exige más coincidencia entre géneros y palabras clave.",
    )
    result_limit = st.slider(
        "Cantidad de recomendaciones",
        min_value=3,
        max_value=10,
        value=6,
        step=1,
    )

reference = movies.loc[movies["title"] == selected_title].iloc[0]
recommendations = recommender.recommend(
    title=selected_title,
    genres=selected_genres,
    min_year=selected_years[0],
    max_year=selected_years[1],
    min_similarity=minimum_similarity,
    limit=result_limit,
)

st.divider()
st.subheader("Tu punto de partida")
reference_col, metric_one, metric_two, metric_three = st.columns([2, 1, 1, 1])
with reference_col:
    st.image(reference["poster_url"], width=220)
    st.markdown(f"### {reference['title']}")
    st.caption(f"{int(reference['year'])} · {reference['genres'].replace('|', ' · ')}")
with metric_one:
    st.metric("Películas en catálogo", len(movies))
with metric_two:
    st.metric("Géneros disponibles", len(genres_available))
with metric_three:
    st.metric("Coincidencias", len(recommendations))

st.subheader("Recomendaciones")
if recommendations.empty:
    st.info("No encontramos coincidencias con estos filtros. Prueba ampliar el rango de años o reducir la similitud mínima.")
else:
    cards = st.columns(3)

    for index, movie in enumerate(recommendations.itertuples()):
        with cards[index % 3]:
            with st.container(border=True):
                st.image(
                    movie.poster_url,
                    use_container_width=True
                )

                st.markdown(f"### {movie.title}")

                st.caption(
                    f"{movie.year} · {movie.genres.replace('|', ' · ')}"
                )

                st.progress(min(float(movie.similarity), 1.0))

                st.markdown(
                    f"**Coincidencia: {movie.similarity_pct:.1f}%**"
                )

    chart_data = recommendations.sort_values("similarity_pct", ascending=True)
    figure = px.bar(
        chart_data,
        x="similarity_pct",
        y="title",
        orientation="h",
        labels={"similarity_pct": "Coincidencia (%)", "title": "Película"},
        title="Coincidencia entre películas",
        text="similarity_pct",
    )
    figure.update_traces(
        marker_color="#d7aa55",
        texttemplate="%{text:.1f}%",
        textposition="outside",
        cliponaxis=False,
    )
    figure.update_layout(
        template="plotly_dark",
        paper_bgcolor="#10141c",
        plot_bgcolor="#10141c",
        font_color="#e8edf4",
        title_font_color="#ffffff",
        margin=dict(l=10, r=45, t=55, b=20),
        xaxis=dict(range=[0, min(110, max(20, float(chart_data["similarity_pct"].max()) + 15))]),
        yaxis_title=None,
        height=max(320, 48 * len(chart_data)),
    )
    st.plotly_chart(figure, use_container_width=True)

    st.subheader("Detalle de resultados")
    table = recommendations[["title", "year", "genres", "similarity_pct"]].rename(
        columns={
            "title": "Película",
            "year": "Año",
            "genres": "Géneros",
            "similarity_pct": "Coincidencia (%)",
        }
    )
    st.dataframe(table, hide_index=True, use_container_width=True)

st.caption(
    "La coincidencia compara géneros y palabras clave del catálogo. No representa una calificación, "
    "una probabilidad de gusto personal ni una opinión crítica."
)
