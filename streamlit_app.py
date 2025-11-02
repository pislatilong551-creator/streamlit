import streamlit as st
import numpy as np
import time
from src.data_generator import generate_random_data

progress_bar = st.sidebar.progress(0)
status_text = st.sidebar.empty()

# Generate initial data using the new function
initial_rows = np.random.randn(1, 1)
all_generated_data = generate_random_data(initial_rows, 100, 5)

chart = st.line_chart(initial_rows)

for i in range(1, 101):
    # Use pre-generated data for each step
    current_rows_index = i * 5  # Assuming 5 rows per iteration
    new_rows = all_generated_data[current_rows_index:current_rows_index + 5]

    status_text.text(f"{i}% complete")
    chart.add_rows(new_rows)
    progress_bar.progress(i)
    time.sleep(0.05)

progress_bar.empty()

# Streamlit widgets automatically run the script from top to bottom. Since
# this button is not connected to any other logic, it just causes a plain
# rerun.
st.button("Rerun")