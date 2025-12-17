import streamlit as st

# Set the title of your application
st.title("My First Streamlit App")

# Add a text input widget
user_name = st.text_input("Enter your name:", "Guest")

# Display a personalized greeting
st.write(f"Hello, {user_name}!")

# Add a slider for a number input
age = st.slider("Select your age:", 0, 100, 25)
st.write(f"You are {age} years old.")

# Add a button
if st.button("Click me!"):
    st.write("Button clicked!")

if st.button("Haribol!"):
    st.write("Said Haribol!")
# Display a DataFrame (example)
import pandas as pd
data = {'Column A': [1, 2, 3], 'Column B': ['X', 'Y', 'Z']}
df = pd.DataFrame(data)
st.dataframe(df)

# outerbounds app start --name streamlitdemo --port 6000
# streamlit run flows/app.py --server.port 6000
