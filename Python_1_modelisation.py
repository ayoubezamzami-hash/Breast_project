# -*- coding: utf-8 -*-

#changer de répertoire
import os
os.chdir("C:/Users/Zatovo/Desktop/demo")

#importer les données de modélisation
import pandas
D = pandas.read_excel("breast_avec_etiquettes.xlsx")
D.info()

#régression logistique -- scikit-learn -- instanciation
from sklearn.linear_model import LogisticRegression
mdl = LogisticRegression()

#modélisation
mdl.fit(D.iloc[:,:-1],D.classe)

#affichage des coefficients
print(pandas.DataFrame(mdl.coef_[0],index=D.columns[:-1]))

#et de la constante
print(mdl.intercept_)

#librairie pour sauvegarde du modèle
import pickle

#référence du fichier - ouverture en écriture binaire
f = open("mon_modele.sav","wb")

#sauvegarde dans le fichier référencé
pickle.dump(mdl, f)

#fichier qu'il faut fermer
f.close()
