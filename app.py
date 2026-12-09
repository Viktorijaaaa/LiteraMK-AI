
import streamlit as st
import time
from pathlib import Path

from src.recommender import recommend_books
from src.baseline_ranked import baseline_search
from src.input_validator import validate_query


# KONFIGURACIJA NA WEB APLIKACIJATA

st.set_page_config(
    page_title="LiteraMK-AI",
    page_icon="📚",
    layout="wide"
)


# FUNKCIJA ZA VCHITUVANJE NA SEMANTICHKIOT MODEL

@st.cache_resource
def load_semantic_model():
    from src.semantic_recommender import recommend_semantic
    return recommend_semantic


# NASLOV I OPIS NA APLIKACIJATA

st.title("📚 LiteraMK-AI")

st.subheader("Откриј ја македонската литература")

st.write(
    "Пронајди литературни дела според твоите интереси "
    "со помош на вештачка интелигенција."
)

st.divider()


# KORISNICHKI VNES

interests = st.text_input(
    "Внеси ги твоите интереси:",
    placeholder="Пример: љубов, семејство, традиција"
)


# IZBOR NA METOD ZA PREPORACHUVANJE

method = st.radio(
    "Избери метод за препорачување:",
    [
        "Ranked Keyword Baseline",
        "TF-IDF + Cosine Similarity",
        "Semantic Embeddings"
    ],
    index=1
)


# OBJASNUVANJE NA IZBRANIOT METOD

if method == "Ranked Keyword Baseline":

    st.info(
        "Препорачување литературни дела според "
        "присуството на клучните зборови во текстот."
    )

elif method == "TF-IDF + Cosine Similarity":

    st.info(
        "Препорачување литературни дела според "
        "важноста и сличноста на зборовите."
    )

else:

    st.info(
        "Препорачување литературни дела според "
        "семантичката и контекстуалната сличност на текстот."
    )


# KOPCHE ZA DOBIVANJE PREPORAKI

if st.button("Пронајди препораки", type="primary"):

    # Normalizacija na korisnichkiot vnes
    query = interests.replace(",", " ").strip()

    # NOVA VALIDACIJA NA KORISNICHKIOT VNES

    is_valid, validation_message = validate_query(query)

    # Ako vnesot e nevaliden, ne generirame preporaki

    if not is_valid:

        st.warning(validation_message)

    # Proverka dali embeddings se dostapni

    elif (
        method == "Semantic Embeddings"
        and not Path(
            "data/processed/book_embeddings.npy"
        ).exists()
    ):

        st.warning(
            "Семантичкиот модел сè уште не е подготвен. "
            "Изберете друг метод."
        )

    else:

        try:

            with st.spinner("Се обработува вашето барање..."):

                # IZBOR NA SOODVETNA FUNKCIJA

                if method == "Ranked Keyword Baseline":

                    recommend_function = baseline_search

                elif method == "TF-IDF + Cosine Similarity":

                    recommend_function = recommend_books

                else:

                    recommend_function = load_semantic_model()


                # MERENJE NA VREMETO NA IZVRSHUVANJE

                start = time.perf_counter()

                recommendations = recommend_function(query)

                end = time.perf_counter()

                response_time = end - start


            # PROVERKA NA REZULTATITE

            if recommendations.empty:

                st.info(
                    "Не се пронајдени релевантни препораки."
                )

            else:

                st.success("Успешно се генерирани препораки!")

                # PRIKAZUVANJE NA OSNOVNI REZULTATI

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Број на препораки",
                    len(recommendations)
                )

                col2.metric(
                    "Време на обработка",
                    f"{response_time:.4f} s"
                )

                col3.metric(
                    "Избран метод",
                    method
                )

                st.subheader("Препорачани литературни дела")

                # Preimenuvanje na kolonite na makedonski

                display_results = recommendations.rename(
                    columns={
                        "title": "Наслов",
                        "author": "Автор",
                        "genre": "Жанр",
                        "similarity_score": "Резултат на сличност",
                        "baseline_score": "Совпаднати зборови"
                    }
                )

                # Zaokruzhuvanje na rezultatite

                if "Резултат на сличност" in display_results.columns:

                    display_results["Резултат на сличност"] = (
                        display_results["Резултат на сличност"].round(4)
                    )

                # PRIKAZUVANJE NA TABELATA

                st.dataframe(
                    display_results,
                    hide_index=True,
                    use_container_width=True
                )

                # DOPOLNITELNO OBJASNUVANJE

                if method == "Ranked Keyword Baseline":

                    st.caption(
                        "Резултатот го покажува бројот на "
                        "совпаднати клучни зборови."
                    )

                else:

                    st.caption(
                        "Повисок резултат означува поголема "
                        "сличност според избраниот модел. "
                        "Резултатот не претставува процент на точност."
                    )

                if method == "Semantic Embeddings":

                    st.caption(
                        "Семантичките препораки се генерираат "
                        "според трите најслични текстуални делови "
                        "од секое литературно дело."
                    )

        except Exception:

            st.error(
                "Настана грешка при генерирањето на препораките."
            )


# DOPOLNITELNI INFORMACII ZA PROEKTOT

st.divider()

st.caption(
    "LiteraMK-AI | AI Book Discovery & Recommendation System"
)
