from langchain_core.prompts import ChatPromptTemplate, FewShotChatMessagePromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st

load_dotenv()







model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.0
)


# examples = [
#     {
#         "Review": "I love this phone."
#         "Sentiment": "Positive",    
#     },
#     {
#         "Review": "Worst product ever."
#     },
#     {
#         "Review": "The product is okay.",
#         "Sentiment": "Neutral"
#     }
# ]


examples = [
    {
        "review":"I love this phone.",
        "sentiments":"Positive"
    },{
        "review":"Worst product ever.",
        "sentiments":"Negative"
    },
    {
        "review":"The product is okay.",
        "sentiments":"Neutral"

    }
]

examp_prompt = ChatPromptTemplate.from_messages([
    ("human", "Review {review}"),
    ("ai", "{sentiments}")
])



few_shot_prompting = FewShotChatMessagePromptTemplate(
    examples=examples,
    example_prompt=examp_prompt
)


# final Prompt 

final_prompt = ChatPromptTemplate.from_messages([
    ("system","You are expert in sentiments classifier"),
    few_shot_prompting,
    ("human", "Review {review}")

])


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

    chain = final_prompt | model

    response = chain.invoke({"review":review})

    st.write(response)