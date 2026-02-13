import app as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Mon premier test Streamlit")

# slider interactif
x = st.slider("Choisis un nombre", 0, 100, 50)
y = x ** 2

st.write(f"Le carré de {x} est {y}")

# graphique simple
fig, ax = plt.subplots()
ax.plot(np.arange(0, 100), np.arange(0, 100)**2)
st.pyplot(fig)
