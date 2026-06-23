import pandas as pd
import random
from datetime import datetime, timedelta
import os

os.makedirs("data", exist_ok=True)

n = 100000

ips = [f"192.168.1.{i}" for i in range(1, 80)]
metodos = ["GET", "POST", "PUT", "DELETE"]
endpoints = ["/login", "/home", "/productos", "/carrito", "/admin", "/api/datos"]

datos = []

inicio = datetime(2026, 6, 1)

for i in range(n):
    timestamp = inicio + timedelta(seconds=random.randint(0, 86400 * 7))
    ip = random.choice(ips)
    metodo = random.choice(metodos)
    endpoint = random.choice(endpoints)
    
    codigo_estado = random.choices(
        [200, 301, 400, 404, 500],
        weights=[75, 5, 7, 8, 5]
    )[0]

    tiempo_respuesta = round(random.uniform(50, 900), 2)
    bytes_respuesta = random.randint(500, 5000)

    anomalia = 0

    if codigo_estado in [404, 500] and tiempo_respuesta > 600:
        anomalia = 1

    if endpoint == "/admin" and codigo_estado in [404, 500]:
        anomalia = 1

    if tiempo_respuesta > 800:
        anomalia = 1

    datos.append([
        timestamp,
        ip,
        metodo,
        endpoint,
        codigo_estado,
        tiempo_respuesta,
        bytes_respuesta,
        anomalia
    ])

df = pd.DataFrame(datos, columns=[
    "timestamp",
    "ip",
    "metodo",
    "endpoint",
    "codigo_estado",
    "tiempo_respuesta",
    "bytes",
    "anomalia"
])

df.to_csv("data/logs_servidor.csv", index=False)

print("Dataset generado correctamente")
print(df.head())
print("Total de registros:", len(df))
print("Total de anomalías:", df["anomalia"].sum())
