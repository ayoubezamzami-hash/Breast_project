# -*- coding: utf-8 -*-

#changer de répertoire
import os
os.chdir("C:/Users/Zatovo/Desktop/demo")

#importer les données de modélisation
import pandas
NewD = pandas.read_excel("breast_sans_etiquettes.xlsx")
NewD.info()

#librairie chargement du modèle
import pickle

#ouverture en lecture binaire
f = open("mon_modele.sav","rb")

#et chargement
mdl = pickle.load(f)

#fermeture du fichier
f.close()

#type de l'objet chargé
print(type(mdl))

#ses coefficients
print(mdl.coef_)

#prédiction
pred = mdl.predict(NewD)

#comptage
import numpy
print(numpy.unique(pred,return_counts=True))

#transformation en data frame
dfPred = pandas.DataFrame(pred,columns=['prediction'])
dfPred.info()

#exportation
dfPred.to_excel("mes_predictions_python.xlsx",index=False)
