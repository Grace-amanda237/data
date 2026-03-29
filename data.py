"""
import streamlit as st
import numpy as np
import pandas as pd  
import matplotlib.pyplot as plt
import seaborn as sns

st.title("File uploader")
st.subheader("input CSV")
uploaded_file = st.file_uploader("choose a file")

if uploaded_file:
    df= pd.read_csv(uploaded_file)
    st.subheader('dataframe')
    st.write(df)
    col1, col2 = st.columns(2)
    with col1:
        fig1 = plt.figure()
        sns.scatterplot(x='EstimatedSalary', y='age', hue='purchased',
                        data=df)
        st.pyplot(fig1)
    with col2:
        fig1 = plt.figure()
        sns.scatterplot(x='EstimatedSalary', y='age', hue='purchased',
                        data=df)
"""
import streamlit as st
import numpy as np
import pandas as pd  
import matplotlib.pyplot as plt
import seaborn as sns

st.title("File uploader")
st.subheader("Input CSV")
uploaded_file = st.file_uploader("Choose a file")

if uploaded_file:
    # Lecture du fichier
    df = pd.read_csv(uploaded_file)
    
    st.subheader('Dataframe')
    st.write(df) # Affiche le tableau de données
    
    # Création des colonnes pour les graphiques
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("Graphique 1")
        fig1, ax1 = plt.subplots() # Version plus stable pour Streamlit
        # /!\ Attention aux majuscules ici (ex: 'Age' au lieu de 'age')
        sns.scatterplot(x='EstimatedSalary', y='Age', hue='Purchased', data=df, ax=ax1)
        st.pyplot(fig1)
        
    with col2:
        st.write("Graphique 2")
        fig2, ax2 = plt.subplots()
        # Ici tu peux changer les axes pour comparer autre chose !
        sns.histplot(df['EstimatedSalary'], kde=True, ax=ax2) 
        st.pyplot(fig2)

