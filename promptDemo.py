import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Prompting Techniques",
    page_icon="🤖",
    layout="wide"
)

# Main heading
st.title("🤖 Prompting Techniques")

st.write(
    "Learn how Zero-Shot, One-Shot, and Few-Shot prompting work with simple examples."
)

st.divider()

# Create three tabs
zero_tab, one_tab, few_tab = st.tabs(
    ["Zero-Shot Prompt", "One-Shot Prompt", "Few-Shot Prompt"]
)

# ---------------------------
# Zero-Shot Prompt
# ---------------------------
with zero_tab:
    st.header("1. Zero-Shot Prompt")

    st.write(
        "In Zero-Shot prompting, we give the AI an instruction without providing any example."
    )

    st.subheader("Example")

    zero_prompt = """
Classify the sentiment of the following review:

Review: I really enjoyed using this product.
"""

    st.code(zero_prompt, language="text")

    st.success("Expected Output: Positive")


# ---------------------------
# One-Shot Prompt
# ---------------------------
with one_tab:
    st.header("2. One-Shot Prompt")

    st.write(
        "In One-Shot prompting, we provide one example before giving the actual input."
    )

    st.subheader("Example")

    one_prompt = """
Classify the sentiment.

Example:
Review: I love this phone.
Sentiment: Positive

Now classify:

Review: This laptop is very slow.
Sentiment:
"""

    st.code(one_prompt, language="text")

    st.error("Expected Output: Negative")


# ---------------------------
# Few-Shot Prompt
# ---------------------------
with few_tab:
    st.header("3. Few-Shot Prompt")

    st.write(
        "In Few-Shot prompting, we provide multiple examples to help the AI understand the expected output."
    )

    st.subheader("Example")

    few_prompt = """
Classify the sentiment.

Example 1:
Review: I love this phone.
Sentiment: Positive

Example 2:
Review: Worst product ever.
Sentiment: Negative

Example 3:
Review: The product is okay.
Sentiment: Neutral

Now classify:

Review: The camera is good, but the battery is poor.
Sentiment:
"""

    st.code(few_prompt, language="text")

    st.info("Expected Output: Neutral or Mixed")


st.divider()

st.caption("Built with Streamlit | Prompt Engineering for Beginners")