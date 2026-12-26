import streamlit as st

# =====================================
# WORDTRIX
# One Word. Infinite Dimensions.
# =====================================

st.set_page_config(
    page_title="WORDTRIX",
    page_icon="📚",
    layout="centered"
)

# Custom design
st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: white;
}
h1 {
    color: #65D6C4;
    text-align: center;
}
.subtitle {
    text-align: center;
    color: #B8C5D6;
    font-size: 17px;
}
</style>
""", unsafe_allow_html=True)

# App heading
st.title("WORDTRIX")

st.markdown(
    '<p class="subtitle">One Word. Infinite Dimensions.</p>',
    unsafe_allow_html=True
)

st.divider()

st.write(
    "Explore how one word can have different meanings "
    "across different subjects and contexts."
)

# Sample multidomain dictionary
dictionary = {
    "environment": {
        "Geography": (
            "The surroundings in which humans, plants "
            "and animals live."
        ),
        "Economics": (
            "External economic conditions that influence "
            "production, consumption and investment."
        ),
        "Computer Science": (
            "The hardware, software and configuration "
            "in which a program operates."
        ),
        "Political Science": (
            "Political institutions, conditions and "
            "relationships surrounding political activity."
        ),
        "History": (
            "The social, political, economic and cultural "
            "conditions of a historical period."
        )
    },

    "capital": {
        "Economics": (
            "Man-made resources used to produce goods "
            "and services."
        ),
        "Geography": (
            "The city where a country's or state's "
            "government is located."
        ),
        "Computer Science": (
            "An uppercase letter, such as A, B or C."
        )
    },

    "cell": {
        "Biology": (
            "The basic structural and functional unit of life."
        ),
        "Computer Science": (
            "A rectangular unit in a spreadsheet."
        )
    },

    "market": {
        "Economics": (
            "A system or arrangement where buyers and "
            "sellers interact to exchange goods and services."
        ),
        "Computer Science": (
            "A platform where software applications "
            "or digital products are distributed."
        )
    },

    "power": {
        "Physics": (
            "The rate at which work is done or energy is transferred."
        ),
        "Political Science": (
            "The ability to influence decisions and control "
            "or direct political outcomes."
        ),
        "Economics": (
            "The ability to influence economic decisions "
            "and market outcomes."
        )
    }
}

# Search area
st.header("🔍 Discover a Word")

word = st.text_input(
    "Enter your word",
    placeholder="Try Environment, Capital, Cell..."
)

if word:

    search_word = word.strip().lower()

    if search_word in dictionary:

        st.success(f"Exploring: {word.title()}")

        meanings = dictionary[search_word]

        st.write(
            f"This word has {len(meanings)} domain-specific meanings."
        )

        for domain, meaning in meanings.items():

            with st.expander(f"📖 {domain}"):

                st.subheader("Meaning")
                st.write(meaning)

    else:

        st.warning(
            "This word is not available in our current dictionary."
        )

        st.info(
            "We will expand Wordtrix with more words "
            "and AI-powered explanations in future versions."
        )

# Footer
st.divider()

st.markdown(
    "<center>WORDTRIX © 2026</center>",
    unsafe_allow_html=True
)

st.caption("Understand every word in every context.")
