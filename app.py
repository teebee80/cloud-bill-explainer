import anthropic
import pandas as pd
import streamlit as st

st.title("Cloud bill explainer")
file = st.file_uploader("Upload a CSV (month, service, cost)", type="csv")

if file:
    df = pd.read_csv(file)
    table = df.pivot_table(index="service", columns="month",
                           values="cost", aggfunc="sum", fill_value=0)
    prev, last = table.columns[-2], table.columns[-1]
    table["change"] = table[last] - table[prev]
    table = table.sort_values("change", ascending=False)
    st.dataframe(table)

    if st.button("Explain"):
        message = anthropic.Anthropic().messages.create(
            model="claude-haiku-5-5",
            max_tokens=1000,
            messages=[{
                "role": "user",
                "content": "Explain these cloud cost changes in plain "
                           "English, in under 100 words. Don't guess causes "
                           "the data doesn't show.\n\n" + table.to_string()
            }],
        )
        for block in message.content:
            if block.type == "text":
                st.write(block.text)