#importation des bibliotheques
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
#Donnees d'apprentissage
x=[[20],[40],[60],[80]]   # surface en (m^2)
y=[100,180,260,340]       # prix en (k$)
#creation du modele
m= LinearRegression()
#Entrenement du modele
m.fit(x,y)
#prediction pour une maison de surface quelconque
surface=[[50]]
m= LinearRegression().fit(x,y)
prediction=m.predict(surface)
print("le prix de cette surface est estimer a :", )
print(m.predict([[50]]))
#visualisation
plt.scatter(50, prediction[0], color="green", marker="*", s=200, label="nouvelle prediction")
plt.scatter(x, y, color="blue", label="donnees reelles")
plt.plot(x, m.predict(x), color="red", label="droite de regression" )
plt.xlabel("surface en (m^2)")
plt.ylabel("prix en (k$)")
plt.title("Regression lineaire : prix d'une maison")
plt.legend()
plt.grid()
plt.show()