import streamlit as st

# List of countries
countries = {"USA": ["washington d.c", "washington dc", "washington"], "France": ["paris"], "Germany": ["berlin"], "Italy": ["rome", "roma"], "Spain": ["madrid"]}

correct_answers = 0
num_questions = 0

for country in countries:
    num_questions += 1

    answer = st.text_input(f"What is the capital of {country}?", key=f"answer_{country}")
    answer = answer.strip().lower()
    valid_answers = [ans.lower() for ans in countries[country]]

    if answer or st.button("Enter", key=f"enter_button_{country}"):
        if answer in valid_answers:    
            st.success("Correct")
            correct_answers += 1
        elif answer not in valid_answers: # CHANGE for else
            st.error(f"Wrong")
            st.write(countries[country][0])
