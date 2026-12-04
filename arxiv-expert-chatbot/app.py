import streamlit as st
import plotly.express as px
from src.paper_search import search_research_papers
from src.expert_chat import generate_explanation
from src.summarizer import summarize_paper
from src.information_extraction import extract_information
from sentence_transformers import SentenceTransformer
from sklearn.decomposition import PCA
embedding_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
st.set_page_config(
    page_title="arXiv Expert Chatbot",
    layout="wide"
)
st.title("arXiv Expert Chatbot")
st.write(
    "An AI research assistant for Computer Science and "
    "Artificial Intelligence research papers."
)
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Choose a feature:",
    [
        "Paper Search",
        "Expert Chat",
        "Paper Summarization",
        "Information Extraction",
        "Concept Visualization"
    ]
)
if page == "Paper Search":
    st.header("Search Research Papers")
    query = st.text_input(
        "Enter a research topic",
        placeholder="e.g. large language models"
    )
    if st.button("Search Papers"):
        if not query.strip():
            st.warning("Please enter a research topic.")
        else:
            with st.spinner("Searching arXiv papers..."):
                results = search_research_papers(
                    query,
                    k=5
                )
            if not results:
                st.warning("No relevant papers found.")
            else:
                st.success(
                    f"Found {len(results)} relevant papers."
                )
                for i, paper in enumerate(results, 1):
                    st.subheader(
                        f"{i}. {paper['title']}"
                    )
                    st.write(
                        f"**Authors:** {paper['authors']}"
                    )
                    st.write(
                        f"**Categories:** {paper['categories']}"
                    )
                    st.write(
                        f"**Relevance Score:** {paper['score']}"
                    )
                    with st.expander("View Abstract"):
                        st.write(
                            paper["abstract"]
                        )
                    st.divider()

elif page == "Expert Chat":
    st.header("Expert Computer Science Chatbot")
    st.write(
        "Ask questions about Computer Science and AI "
        "using research papers from arXiv."
    )
    if "conversation_history" not in st.session_state:
        st.session_state.conversation_history = []
    question = st.text_input(
        "Ask your question",
        placeholder="e.g. What are large language models?"
    )
    if st.button("Generate Expert Answer"):
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            with st.spinner(
                "Searching papers and generating answer..."
            ):
                results = search_research_papers(
                    question,
                    k=3
                )
                if results:
                    context_parts = []
                    for i, paper in enumerate(results, 1):
                        context_parts.append(
                            f"""
Paper {i}
Title: {paper["title"]}
Categories: {paper["categories"]}

Abstract:
{paper["abstract"]}
"""
                        )
                    context = "\n".join(context_parts)
                    answer = generate_explanation(
                        question,
                        context,
                        st.session_state.conversation_history
                    )
                    st.session_state.conversation_history.append(
                        {
                            "question": question,
                            "answer": answer
                        }
                    )
                else:
                    answer = None
            if not results:
                st.warning(
                    "No relevant research papers were found."
                )
            else:
                st.subheader("Expert Answer")
                st.write(answer)
                st.subheader("Research Sources")
                for i, paper in enumerate(results, 1):
                    with st.expander(
                        f"{i}. {paper['title']}"
                    ):
                        st.write(
                            f"**Authors:** {paper['authors']}"
                        )
                        st.write(
                            f"**Categories:** {paper['categories']}"
                        )
                        st.write(
                            paper["abstract"]
                        )
    if st.session_state.conversation_history:
        st.divider()
        st.subheader("Conversation")
        for item in st.session_state.conversation_history:
            st.markdown(
                f"**You:** {item['question']}"
            )
            st.markdown(
                f"**Expert:** {item['answer']}"
            )
elif page == "Paper Summarization":
    st.header("Research Paper Summarization")
    st.write(
        "Search for a research paper and generate a concise "
        "summary using the open-source LLM."
    )
    query = st.text_input(
        "Search for a paper",
        placeholder="e.g. large language models"
    )
    if st.button("Find Papers"):
        if not query.strip():
            st.warning("Please enter a research topic.")
        else:
            with st.spinner("Searching research papers..."):
                results = search_research_papers(
                    query,
                    k=5
                )
            if not results:
                st.warning("No relevant papers found.")
            else:
                st.session_state.summary_results = results
    if "summary_results" in st.session_state:
        results = st.session_state.summary_results
        paper_options = {
            paper["title"]: paper
            for paper in results
        }
        selected_title = st.selectbox(
            "Select a paper to summarize",
            list(paper_options.keys())
        )
        selected_paper = paper_options[selected_title]
        st.subheader(selected_paper["title"])
        st.write(
            f"**Authors:** {selected_paper['authors']}"
        )
        st.write(
            f"**Categories:** {selected_paper['categories']}"
        )
        with st.expander("View Abstract"):
            st.write(
                selected_paper["abstract"]
            )
        if st.button("Generate Summary"):
            with st.spinner("Generating paper summary..."):
                summary = summarize_paper(
                    selected_paper
                )
            st.subheader("Research Summary")
            st.write(summary)

elif page == "Information Extraction":
    st.header("Research Information Extraction")
    st.write(
        "Extract research problems, methods, findings, key concepts, "
        "and entities from arXiv papers."
    )
    query = st.text_input(
        "Search for a research paper",
        placeholder="e.g. transformer models"
    )
    if st.button("Find Papers for Extraction"):
        if not query.strip():
            st.warning("Please enter a research topic.")
        else:
            with st.spinner("Searching research papers..."):
                results = search_research_papers(
                    query,
                    k=5
                )
            if not results:
                st.warning("No relevant papers found.")
            else:
                st.session_state.extraction_results = results
    if "extraction_results" in st.session_state:
        results = st.session_state.extraction_results
        paper_options = {
            paper["title"]: paper
            for paper in results
        }
        selected_title = st.selectbox(
            "Select a paper",
            list(paper_options.keys())
        )
        selected_paper = paper_options[selected_title]
        st.subheader(selected_paper["title"])
        st.write(
            f"**Authors:** {selected_paper['authors']}"
        )
        st.write(
            f"**Categories:** {selected_paper['categories']}"
        )
        if st.button("Extract Research Information"):
            with st.spinner("Extracting research information..."):
                information = extract_information(
                    selected_paper
                )
            st.subheader("Research Problem")
            if information["research_problem"]:
                for item in information["research_problem"]:
                    st.write(f"- {item}")
            else:
                st.write("No specific research problem detected.")
            st.subheader("Methods / Approach")
            if information["methods"]:
                for item in information["methods"]:
                    st.write(f"- {item}")
            else:
                st.write("No specific method information detected.")
            st.subheader("Findings / Results")
            if information["findings"]:
                for item in information["findings"]:
                    st.write(f"- {item}")
            else:
                st.write("No specific findings detected.")
            st.subheader("Key Concepts")
            if information["key_concepts"]:
                st.write(
                    ", ".join(information["key_concepts"])
                )
            else:
                st.write("No key concepts detected.")
            st.subheader("Named Entities")
            if information["entities"]:
                st.write(
                    ", ".join(information["entities"])
                )
            else:
                st.write("No named entities detected.")

elif page == "Concept Visualization":
    st.header("Research Concept Visualization")
    st.write(
        "Visualize the semantic relationships between research papers "
        "using sentence embeddings and PCA dimensionality reduction."
    )
    query = st.text_input(
        "Enter a research topic",
        placeholder="e.g. transformer models"
    )
    if st.button("Visualize Research Concepts"):
        if not query.strip():
            st.warning("Please enter a research topic.")
        else:
            with st.spinner("Searching research papers..."):
                results = search_research_papers(
                    query,
                    k=10
                )
            if not results:
                st.warning("No relevant papers found.")
            else:
                with st.spinner("Creating semantic research map..."):
                    texts = []
                    for paper in results:
                        text = (
                            paper["title"]
                            + ". "
                            + paper["abstract"]
                        )
                        texts.append(text)
                    embeddings = embedding_model.encode(
                        texts,
                        show_progress_bar=False
                    )
                    pca = PCA(
                        n_components=2
                    )
                    coordinates = pca.fit_transform(
                        embeddings
                    )
                    visualization_data = []
                    for i, paper in enumerate(results):
                        visualization_data.append(
                            {
                                "Paper": paper["title"],
                                "Category": paper["categories"],
                                "X": coordinates[i][0],
                                "Y": coordinates[i][1]
                            }
                        )
                    fig = px.scatter(
                        visualization_data,
                        x="X",
                        y="Y",
                        color="Category",
                        hover_name="Paper",
                        title="Semantic Research Paper Map",
                        labels={
                            "X": "Semantic Dimension 1",
                            "Y": "Semantic Dimension 2"
                        }
                    )
                    fig.update_traces(
                        marker=dict(
                            size=12
                        )
                    )
                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )
                    st.subheader(
                        "How to interpret the visualization"
                    )
                    st.write(
                        "Each point represents a research paper. "
                        "Papers that appear closer together have more "
                        "similar semantic representations based on "
                        "their titles and abstracts."
                    )
                    st.write(
                        "The two axes are PCA dimensions that compress "
                        "the high-dimensional sentence embeddings into "
                        "a two-dimensional research map."
                    )