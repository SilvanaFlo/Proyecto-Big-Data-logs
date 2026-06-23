import pandas as pd
import os
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, ConfusionMatrixDisplay

os.makedirs("img", exist_ok=True)

df = pd.read_csv("data/logs_servidor.csv")

X = df[["codigo_estado", "tiempo_respuesta", "bytes"]]
y = df["anomalia"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

modelo = RandomForestClassifier(n_estimators=100, random_state=42)
modelo.fit(X_train, y_train)

y_pred = modelo.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("RESULTADOS DEL MODELO")
print("Accuracy:", round(accuracy, 4))
print("Precision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1-score:", round(f1, 4))

cm = confusion_matrix(y_test, y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm)
disp.plot()
plt.title("Matriz de confusión - Random Forest")
plt.savefig("img/matriz_confusion.png")
plt.close()

df["hora"] = pd.to_datetime(df["timestamp"]).dt.hour

df.groupby("hora").size().plot(kind="bar")
plt.title("Tráfico por hora")
plt.xlabel("Hora")
plt.ylabel("Número de solicitudes")
plt.tight_layout()
plt.savefig("img/trafico_por_hora.png")
plt.close()

df["codigo_estado"].value_counts().sort_index().plot(kind="bar")
plt.title("Distribución de códigos de estado")
plt.xlabel("Código HTTP")
plt.ylabel("Cantidad")
plt.tight_layout()
plt.savefig("img/codigos_estado.png")
plt.close()

df["anomalia"].value_counts().plot(kind="bar")
plt.title("Distribución de registros normales y anómalos")
plt.xlabel("Clase")
plt.ylabel("Cantidad")
plt.tight_layout()
plt.savefig("img/distribucion_anomalias.png")
plt.close()

print("Gráficas guardadas en la carpeta img/")
