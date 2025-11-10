import streamlit as st
import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
import seaborn as sns
from pandas.plotting import scatter_matrix


# Lecture du fichier CSV

try:
    fichier = 'pollution.csv'
    col = ['Temperature', 'Humidity', 'PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 'Proximite_zones_industrielles']
    data = pd.read_csv(fichier, names=col)
    mesures = [f'mesure {i}' for i in range(1, len(data)+1)]
    data.index = mesures
    data = data.apply(pd.to_numeric, errors='coerce')  
except Exception as e:
    st.write('Erreur de Lecture ....')
    st.stop()

# Barre latérale

st.sidebar.title('Navigation')
menu = st.sidebar.selectbox('Choisir un volet', ['Accueil', 'Aperçu des données', 'Visualisation', 'Etude de corrélation'])


# ACCUEIL

if menu == 'Accueil':
    st.markdown(
        """
        <div style='text-align:center'>
        <h1 style='color:blue'> Analyse des données sur la pollution atmosphérique </h1>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.subheader('Afficher les données')
    st.dataframe(data)


# APERÇU DES DONNÉES

elif menu == 'Aperçu des données':
    st.subheader('Aperçu du jeu de données :')
    st.dataframe(data.head(10))

    st.subheader('Statistiques descriptives :')
    st.write(data.describe())

    st.subheader('Dimensions du dataset :')
    st.write(f"Nombre de lignes : {data.shape[0]}")
    st.write(f"Nombre de colonnes : {data.shape[1]}")

    st.subheader('Types de données :')
    st.write(data.dtypes)

    # Distribution d'un polluant clé
    st.subheader('Distribution du CO :')
    figure, ax = plt.subplots()
    data['CO'].plot(kind='hist', bins=20, color='green', edgecolor='black', ax=ax)
    ax.set_xlabel('Concentration de CO (mg/m³)')
    ax.set_ylabel('Fréquence')
    ax.set_title('Distribution du monoxyde de carbone (CO)')
    st.pyplot(figure)


# VISUALISATION DES DONNÉES

elif menu == 'Visualisation':
    st.header('Techniques de Visualisation :')

    numeric_data = data.select_dtypes(include=[np.number])
    if numeric_data.empty:
        st.warning("Aucune donnée numérique à visualiser.")
    else:
        # Histogrammes
        st.subheader('Histogrammes')
        numeric_data.hist(bins=20, figsize=(15,10), layout=(3,3), grid=True)
        st.pyplot(plt.gcf())

        # Histogramme spécifique
        st.subheader('Histogramme pour PM2.5')
        figure, ax = plt.subplots()
        ax.hist(data['PM2.5'], bins=20, edgecolor='black')
        ax.set_xlabel('Concentration PM2.5 (µg/m³)')
        ax.set_ylabel('Fréquence')
        st.pyplot(figure)

        # Graphes de densité
        st.subheader('Graphes de densité')
        numeric_data.plot(kind='density', layout=(3,3), sharex=False, sharey=False, figsize=(15,20), subplots=True)
        st.pyplot(plt.gcf())

        # Boîtes à moustaches
        st.subheader('Boîtes à moustaches')
        numeric_data.plot(kind='box', layout=(3,3), sharex=False, sharey=False, figsize=(15,20), subplots=True)
        st.pyplot(plt.gcf())

        # Diagramme de dispersion
        st.subheader('Diagramme de dispersion')
        scatter_matrix(numeric_data, figsize=(20,20), color='g')
        st.pyplot(plt.gcf())

        # Pairplot complet
        st.subheader('Pairplot')
        sns.pairplot(data)
        st.pyplot(plt.gcf())

        # Pairplot (PM2.5 / PM10 / CO)
        st.subheader('Pairplot (PM2.5 / PM10 / CO)')
        graphe = sns.pairplot(data, vars=['PM2.5', 'PM10', 'CO'])
        st.pyplot(graphe.fig)


# ETUDE DE CORRÉLATION

elif menu == 'Etude de corrélation':
    st.subheader('Etude de corrélation')
    numeric_data = data.select_dtypes(include=[np.number])
    if numeric_data.empty:
        st.warning("Aucune colonne numérique à corréler.")
    else:
        corr = numeric_data.corr()
        figure, ax = plt.subplots(figsize=(12,8))
        sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', ax=ax)
        ax.set_title('Matrice de corrélation entre les variables de pollution', fontsize=14, color='blue')
        st.pyplot(figure)

# RAPPORT FINAL 

"""
Objectif :
Le but du projet était d’analyser les données sur la qualité de l’air
et de voir quels polluants influencent le plus la pollution.
Avec Streamlit, j’ai pu afficher les données, les graphiques et la corrélation.

Méthode :
J’ai lu le fichier CSV, fait des statistiques simples et créé
des graphiques comme les histogrammes, les boîtes à moustaches
et les pairplots pour mieux comprendre les données.

Résultats :
Les polluants PM2.5, PM10 et CO sont les plus liés à la pollution.
On voit aussi que certaines valeurs sont très élevées.

Recommandations :
Il faut réduire les émissions, planter plus d’arbres
et surveiller régulièrement les niveaux de pollution.

Conclusion :
Ce projet m’a aidée à apprendre à analyser et visualiser des données
et à mieux comprendre les causes de la pollution.
"""