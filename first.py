from pyarrow import dictionary
import streamlit as st
st.title('Hello world')
st.header('Header')
st.subheader('Subheader')
st.write('Write')
st.text('Text')
st.markdown('Markdown')

st.markdown('''# h1 tag 
## h2 tag
### h3 tag
:moon</br>

** bold text **

* italic text *
''')


st.latex(r'''$\LaTeX$ ''')

st.latex(r''' $\LaTeX$ ''')

st.write('harsh','gupta')

st.write(st)
st.write(dictionary)


