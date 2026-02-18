import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import altair as alt
# Generate random data
data = pd.DataFrame(np.random.randn(100, 3), columns=['x', 'y', 'z'])

# Display dataframe and built-in charts
st.dataframe(data)
st.line_chart(data)
st.area_chart(data)
st.bar_chart(data)

# Create a Matplotlib figure
fig, ax = plt.subplots()
ax.plot(data['x'], label='x')
ax.plot(data['y'], label='y')
ax.plot(data['z'], label='z')
ax.set_title('My Matplotlib Plot')
ax.legend()

# Display the figure
st.pyplot(fig)



#alter chart 
chart=alt.Chart(data).mark_line().encode(x='x',y='y')

st.altair_chart(chart)
st.altair_chart(chart,use_container_width=True)
st.graphviz_chart('digraph {A -> B; B -> C; C -> A}')

st.map()

st.image('https://www.streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png')


st.video('https://www.youtube.com/watch?v=KlMmBqRJUOY')


st.audio('https://www.youtube.com/watch?v=KlMmBqRJUOY')

st.file_uploader('Upload a file')

st.camera_input('Take a photo')

st.color_picker('Pick a color')

