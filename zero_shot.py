from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.0
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are expert in sentiments classifier"),


        # one example 
        ("human", "Review: I really love this product"),
        ("ai", "Positive")


        # Actual Input
        ("human","review {review}")
    ]
)

st.set_page_config(
    page_title="Zero-shot prompt"
)

st.title("Zero-shot prompt")

review= st.text_area("" \
"Enter the review" , height= 150, placeholder="Example: The Camera is good but the battery is poor")



if st.button("classifiy sentiment"):
    if review.strip() == "":
        st.warning("Please enter the review")
        st.stop()

    chain = prompt | model

    response = chain.invoke({"review":review})

    st.write(response)

