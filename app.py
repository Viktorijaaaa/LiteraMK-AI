import logging

import streamlit as st

from src.config import TOP_CHUNKS_PER_BOOK

from src.services.recommendation_service import (
    get_recommendations,
    RecommendationError,
    METHODS,
    BASELINE,
    TFIDF,
    SEMANTIC
)


# KONFIGURACIJA NA APLIKACIJATA

st.set_page_config(
    page_title="LiteraMK-AI",
    page_icon="📚",
    layout="wide"
)

logger = logging.getLogger(__name__)


# NASLOV I OPIS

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


# IZBOR NA METOD

method = st.radio(
    "Избери метод за препорачување:",
    METHODS,
    index=1
)

descriptions = {

    BASELINE:
        "Препорачување според присуството на "
        "клучните зборови во текстот.",

    TFIDF:
        "Препорачување според важноста "
        "и сличноста на зборовите.",

    SEMANTIC:
        "Препорачување според семантичката "
        "и контекстуалната сличност на текстот."
}

st.info(descriptions[method])


# OPCIJA ZA NEPOZNATI ZBOROVI

allow_unknown = st.checkbox(
    "Дозволи пребарување со непознати зборови",
    value=False,
    help=(
        "Користете ја оваа опција само ако сте сигурни "
        "дека внесениот збор е правилен."
    )
)


# PRIKAZUVANJE PREPORAKI

if st.button("Пронајди препораки", type="primary"):

    try:

        with st.spinner("Се обработува вашето барање..."):

            result = get_recommendations(
                interests,
                method,
                allow_unknown=allow_unknown
            )

        recommendations = result.recommendations

        if recommendations.empty:

            st.info("Не се пронајдени релевантни препораки.")

        else:

            st.success("Успешно се генерирани препораки!")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Број на препораки",
                len(recommendations)
            )

            col2.metric(
                "Време на препорака",
                f"{result.response_time:.4f} s"
            )

            col3.metric(
                "Избран метод",
                method
            )

            st.caption(
                "Времето не го вклучува почетното "
                "вчитување на моделот."
            )

            st.subheader("Препорачани литературни дела")

            display_results = recommendations.rename(
                columns={
                    "title": "Наслов",
                    "author": "Автор",
                    "genre": "Жанр",
                    "similarity_score": "Резултат на сличност",
                    "baseline_score": "Совпаднати зборови"
                }
            )

            if "Резултат на сличност" in display_results.columns:

                display_results["Резултат на сличност"] = (
                    display_results[
                        "Резултат на сличност"
                    ].round(4)
                )

            st.dataframe(
                display_results,
                hide_index=True,
                use_container_width=True
            )

            if method == BASELINE:

                st.caption(
                    "Резултатот го покажува бројот "
                    "на совпаднати клучни зборови."
                )

            else:

                st.caption(
                    "Повисок резултат означува поголема "
                    "сличност. Тој не претставува "
                    "процент на точност."
                )

            if method == SEMANTIC:

                st.caption(
                    f"Препораките се базираат на "
                    f"најмногу {TOP_CHUNKS_PER_BOOK} најслични "
                    "текстуални делови од секое дело."
                )

            if allow_unknown:

                st.warning(
                    "Овозможено е пребарување со непознати "
                    "зборови. Релевантноста на препораките "
                    "не е загарантирана."
                )

    except RecommendationError as error:

        st.warning(str(error))

    except Exception:

        logger.exception("Recommendation failed")

        st.error(
            "Настана грешка при генерирањето на препораките."
        )


st.divider()

st.caption(
    "LiteraMK-AI | AI Book Discovery & Recommendation System"
)