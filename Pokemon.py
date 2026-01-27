import random
import pandas as pd
import numpy as np
import random
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    roc_auc_score,
    classification_report,
    roc_curve,
)
from sklearn.ensemble import RandomForestClassifier

data = []
ganador = []
datos = []

class Pokemon:
        def __init__(self, nombre, vida, ataque1, daño1, ataque2, daño2, critica, paralisis):
            self.nombre = nombre
            self.vida = vida
            self.paraliza = False
            self.turnosParalizado = 3
            self.fallo = False
            self.ataque1 = ataque1
            self.ataque2 = ataque2
            self.daño1 = daño1
            self.daño2 = daño2
            self.ataques_normales = 0
            self.criticos = 0
            self.turnos = 0
            self.tiempoParalizado = 0
            self.fallos = 0
            self.registroAtaques = []
            self.dañoTotal = sum(self.registroAtaques) 
            self.critica = critica
            self.paralisis = paralisis
                
        def Probabilidad_Fallar(self):
            valor = random.randint(1, 5)
            if valor == 2:
                return True
            else:
                return False

        def GolpeCritico(self):
            valor = random.randint(1,self.critica)
            if valor == random.randint(1,self.critica):
                return True
            else:
                return False

        def atacar(self, daño, oponente):
            if self.Probabilidad_Fallar() != True:
                if self.GolpeCritico() != True:
                    self.ataques_normales += 1
                    dañoReal = daño * random.uniform(0.8, 1.3)
                    oponente.vida -= dañoReal
                    self.registroAtaques.append(dañoReal)
                else:
                    self.criticos += 1
                    dañoReal = daño * random.uniform(3, 6)
                    oponente.vida -= dañoReal
                    print("GOLPE CRITICO!")
                    self.registroAtaques.append(dañoReal)

            else:
                print(f"{self.nombre} quiso atacar, pero fallo!")
                self.fallos += 1
                

        def paralizado(self, oponente):
             posibilidadParalizado = random.randint(1,self.paralisis)
             if posibilidadParalizado == 3:
                  oponente.paraliza = True
                  print(f"{oponente.nombre} fue paralizado!")
             else: 
                print(f"{self.nombre} fallo, no pudo paralizar nada!")



class Batalla:
    def __init__(self, jugador1, jugador2, primero):
        self.primer_jugador = jugador1
        self.segundo_jugador = jugador2
        self.primero = primero
    
    def ataques(self, jugador, oponente, ataque, daño):
        if ataque == "atacar":
            jugador.atacar(daño, oponente)
            print(oponente.vida)
        elif ataque == "paralizar":
            jugador.paralizado(oponente)    
    def dañoPromedio(jugador):
        try:
            return sum(jugador.registroAtaques) / len(jugador.registroAtaques)
        except ZeroDivisionError:
            return 0
    def pelea(self):

        while self.primer_jugador.vida > 0 and self.segundo_jugador.vida > 0:
            if self.primer_jugador.paraliza == False and self.primer_jugador.vida > 0:
                self.primer_jugador.turnos += 1
                desicion = np.random.randint(1,3)

                if desicion == 1:
                    self.ataques(self.primer_jugador, self.segundo_jugador, self.primer_jugador.ataque1, self.primer_jugador.daño1)
                    
                
                if desicion == 2:
                    self.ataques(self.primer_jugador, self.segundo_jugador, self.primer_jugador.ataque2, self.primer_jugador.daño2)

            elif self.primer_jugador.paraliza == True and self.primer_jugador.vida > 0:
                print(f"{self.primer_jugador.nombre} esta paralizado! podra atacar en {self.primer_jugador.turnosParalizado} turnos")
                self.primer_jugador.turnosParalizado -= 1
                self.primer_jugador.tiempoParalizado += 1
                if self.primer_jugador.turnosParalizado == 0:
                    self.primer_jugador.paraliza = False
                    self.primer_jugador.turnosParalizado = 3
                    


            if self.segundo_jugador.paraliza == False and self.segundo_jugador.vida > 0:
                desicion = random.randint(1,3)
                self.segundo_jugador.turnos += 1
                if desicion == 1:
                    self.ataques(self.segundo_jugador, self.primer_jugador, self.segundo_jugador.ataque1, self.segundo_jugador.daño1)
                    
                
                if desicion == 2:
                    self.ataques(self.segundo_jugador, self.primer_jugador, self.segundo_jugador.ataque2, self.segundo_jugador.daño2)
            

            elif self.segundo_jugador.paraliza == True and self.segundo_jugador.vida > 0:
                self.segundo_jugador.tiempoParalizado += 1
                print(f"{self.segundo_jugador.nombre} esta paralizado! podra atacar en {self.segundo_jugador.turnosParalizado} turnos")
                self.segundo_jugador.turnosParalizado -= 1
                if self.segundo_jugador.turnosParalizado == 0:
                    self.segundo_jugador.paraliza = False
                    self.segundo_jugador.turnosParalizado = 3
                    
        ganador_real = self.primer_jugador if self.primer_jugador.vida > 0 else self.segundo_jugador

        #print(f"final!, el ganador es: {self.primer_jugador.nombre if self.primer_jugador.vida > 0 else self.segundo_jugador.nombre}")
        categorias = pd.DataFrame({
                    "Ataques normales": [self.primer_jugador.ataques_normales, self.segundo_jugador.ataques_normales], 
                    "Ataques Criticos":[self.primer_jugador.criticos, self.segundo_jugador.criticos], 
                    "Turnos":[self.primer_jugador.turnos, self.segundo_jugador.turnos], 
                    "Turnos paralizado":[self.primer_jugador.tiempoParalizado, self.segundo_jugador.tiempoParalizado], 
                    "Fallos": [self.primer_jugador.fallos, self.segundo_jugador.fallos],
                    "Daño Total": [sum(self.primer_jugador.registroAtaques), sum(self.segundo_jugador.registroAtaques)],
                    "Daño Promedio": [Batalla.dañoPromedio(self.primer_jugador), Batalla.dañoPromedio(self.segundo_jugador)],
                    "Ganador": [self.segundo_jugador.nombre if self.segundo_jugador.vida > 0 else self.primer_jugador.nombre]
                    
}, index=[self.primer_jugador.nombre, self.segundo_jugador.nombre] )   
        df = pd.DataFrame(
        {
            "Ataque 1, jugador 1": [self.primer_jugador.ataque1],
            "Daño 1, jugador 1": [self.primer_jugador.daño1],
            "Ataque 2, jugador 1": [self.primer_jugador.ataque2],
            "Daño 2, jugador 1": [self.primer_jugador.daño2],
            "Ataque 1, jugador 2": [self.segundo_jugador.ataque1],
            "Daño 1, jugador 2": [self.segundo_jugador.daño1],
            "Ataque 2, jugador 2": [self.segundo_jugador.ataque2],
            "Daño 2, jugador 2": [self.segundo_jugador.daño2],
            "Critica, jugador 1": [self.primer_jugador.critica],
            "Paralisis, jugador 1": [self.primer_jugador.paralisis],
            "Critica, jugador 2": [self.segundo_jugador.critica],
            "Paralisis, jugador 2": [self.segundo_jugador.paralisis],
            "Primero": [self.primero.nombre],
            "Ganador": [0 if ganador_real.nombre == self.primero.nombre else 1]
        }
    )
        ganador.append(self.segundo_jugador.nombre if self.segundo_jugador.vida > 0 else self.primer_jugador.nombre)
        datos.append(df) 
        data.append(categorias)
        self.primer_jugador.vida = 100
        self.segundo_jugador.vida = 100
        
def decidirAtaque(objeto):
    posibilidad = random.randint(1,2)
    if posibilidad == 1 or objeto.ataque1 == "paralizar":
        return "atacar"
    else:
        return "paralizar"
    
def decidirDaño(objeto):
    if objeto == "paralizar":
        return 0
    else:
        return random.randint(8,15)


for i in range (1000):   
    p1 = Pokemon("Pikachu", random.randint(70,100), "atacar", 0, "atacar", 0, random.randint(5,10), random.randint(5,10))
    p2 = Pokemon("Charmander", random.randint(70, 100), "atacar", 0, "atacar", 0, random.randint(5,10), random.randint(5,10))
    p1.ataque1 = decidirAtaque(p1)
    p1.ataque2 = decidirAtaque(p1)
    p1.daño1 = decidirDaño(p1.ataque1)
    p1.daño2 = decidirDaño(p1.ataque2)
    p2.ataque1 = decidirAtaque(p2)
    p2.ataque2 = decidirAtaque(p2)
    p2.daño1 = decidirDaño(p2.ataque1)
    p2.daño2 = decidirDaño(p2.ataque2)
    if random.randint(1,2) == 1:
        Batalla(p1, p2, p1).pelea()    
    else:
        Batalla(p2,p1, p2).pelea()

LotData = pd.concat(data)
TrainData = pd.concat(datos)
Pikachu = 0 
Charmander = 0
print(LotData.groupby(LotData.index).agg({
    "Ataques normales": "sum",
    "Ataques Criticos": "sum",
    "Turnos": "sum",
    "Turnos paralizado": "sum",
    "Fallos": "sum",
    "Daño Total": "sum",
    "Daño Promedio": "mean"
})
)
for i in ganador:
    if i == "Pikachu":
        Pikachu += 1
    else:
        Charmander += 1
PorcentajePikachu = Pikachu / len(ganador) * 100 
PorcentajeCharmander = Charmander / len(ganador) * 100
print (PorcentajePikachu)        

if PorcentajePikachu > PorcentajeCharmander:
    print(f"Es mas probable que pikachu gane, ya que gano un {PorcentajePikachu}% de las veces")
else:
    print(f"Es mas probable que charmander gane, ya que gano un {PorcentajeCharmander}% de las veces")

plt.pie([PorcentajePikachu, PorcentajeCharmander], labels= ["Pikachu", "Charmander"], autopct="%1.1f%%")
plt.title("Que pendejo gano mas?")
plt.show()

TrainData_encoded = pd.get_dummies(
    TrainData,
    columns=[
        "Ataque 1, jugador 1",
        "Ataque 2, jugador 1",
        "Ataque 1, jugador 2",
        "Ataque 2, jugador 2",
        "Primero"
    ],
    drop_first=True
)

def predecir():
    x = TrainData_encoded.drop('Ganador', axis=1)
    y = TrainData_encoded['Ganador']

    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42, stratify=y)

    scaler = StandardScaler()
    x_scaled_train = scaler.fit_transform(x_train)
    x_scaled_test = scaler.transform(x_test)


    model = RandomForestClassifier(random_state=42, class_weight="balanced")
    model.fit(x_scaled_train, y_train)

    y_pred = model.predict(x_scaled_test)

    print(round((accuracy_score(y_test, y_pred))*100, 2))
    print("Accuracy:", round(accuracy_score(y_test, y_pred) *100, 4))
    print("Precision:", round(precision_score(y_test, y_pred)*100, 4))
    print("Recall:", round(recall_score(y_test, y_pred)*100, 4))
    print("\nClassification Report:\n", classification_report(y_test, y_pred))

predecir()
