# Proyecto Big Data: Detección de anomalías en logs de servidores

## Descripción

Este proyecto implementa un pipeline de Big Data para la detección de anomalías en registros (logs) de servidores web. El sistema genera un conjunto de datos sintético de gran volumen, lo almacena en Hadoop HDFS y aplica un modelo de Machine Learning basado en Random Forest para identificar comportamientos anómalos.

El objetivo es demostrar un flujo completo de procesamiento de datos que incluya ingesta, almacenamiento distribuido, análisis predictivo y visualización de resultados.

---

## Objetivos

### Objetivo General

Diseñar e implementar un pipeline de Big Data para el análisis de registros de servidores y la detección automática de anomalías utilizando Hadoop HDFS y técnicas de aprendizaje automático.

### Objetivos Específicos

- Generar un conjunto de datos representativo de registros de servidores.
- Almacenar la información en Hadoop HDFS.
- Aplicar técnicas de análisis y clasificación.
- Evaluar el desempeño del modelo predictivo mediante métricas estándar.
- Generar visualizaciones que permitan interpretar los resultados obtenidos.

---

## Tecnologías Utilizadas

- Python 3
- Pandas
- Scikit-Learn
- Matplotlib
- Hadoop HDFS
- Git
- GitHub

---

## Estructura del Proyecto

```text
proyecto_big_data_logs/
│
├── data/
│   └── logs_servidor.csv
│
├── src/
│   ├── generar_dataset.py
│   └── modelo.py
│
├── img/
│   ├── matriz_confusion.png
│   ├── trafico_por_hora.png
│   ├── codigos_estado.png
│   └── distribucion_anomalias.png
│
└── README.md
```

---

## Arquitectura del Sistema

```text
Generación de Logs (Python)
              │
              ▼
       Dataset CSV
              │
              ▼
      Hadoop HDFS
              │
              ▼
    Procesamiento y Análisis
              │
              ▼
 Modelo Predictivo (Random Forest)
              │
              ▼
        Visualización
              │
              ▼
          Resultados
```

---

## Dataset

El conjunto de datos generado contiene:

- 100,000 registros
- Direcciones IP simuladas
- Métodos HTTP (GET, POST, PUT, DELETE)
- Endpoints web
- Códigos de estado HTTP
- Tiempo de respuesta
- Tamaño de respuesta
- Etiqueta de anomalía

### Variables

| Variable | Descripción |
|-----------|-------------|
| timestamp | Fecha y hora del evento |
| ip | Dirección IP |
| metodo | Método HTTP |
| endpoint | Recurso solicitado |
| codigo_estado | Código HTTP |
| tiempo_respuesta | Tiempo de respuesta en ms |
| bytes | Tamaño de la respuesta |
| anomalia | Clase objetivo (0 = normal, 1 = anómalo) |

---

## Instalación

### Actualizar repositorios

```bash
sudo apt update
```

### Instalar dependencias

```bash
sudo apt install python3-pandas python3-sklearn python3-matplotlib -y
```

---

## Ejecución

### 1. Generar el dataset

```bash
python3 src/generar_dataset.py
```

Salida esperada:

```text
Dataset generado correctamente
Total de registros: 100000
Total de anomalías: 16253
```

---

### 2. Iniciar Hadoop HDFS

```bash
start-dfs.sh
```

Verificar:

```bash
jps
```

Debe mostrar procesos similares a:

```text
NameNode
DataNode
SecondaryNameNode
```

---

### 3. Crear directorio en HDFS

```bash
hdfs dfs -mkdir -p /user/silvanafg/logs
```

---

### 4. Cargar dataset a HDFS

```bash
hdfs dfs -put data/logs_servidor.csv /user/silvanafg/logs/
```

Verificar:

```bash
hdfs dfs -ls /user/silvanafg/logs
```

---

### 5. Ejecutar el modelo predictivo

```bash
python3 src/modelo.py
```

---

## Modelo Predictivo

Se utilizó un clasificador:

### Random Forest

Variables utilizadas:

- codigo_estado
- tiempo_respuesta
- bytes

Variable objetivo:

- anomalia

División de datos:

- Entrenamiento: 80%
- Prueba: 20%

---

## Resultados

### Métricas obtenidas

| Métrica | Valor |
|----------|----------|
| Accuracy | 0.9832 |
| Precision | 0.9834 |
| Recall | 0.9123 |
| F1-Score | 0.9465 |

### Interpretación

- Accuracy: El modelo clasificó correctamente el 98.32% de los registros.
- Precision: Cuando identifica una anomalía, acierta el 98.34% de las veces.
- Recall: Detecta el 91.23% de las anomalías reales.
- F1-Score: Presenta un equilibrio adecuado entre precisión y sensibilidad.

---

## Visualizaciones Generadas

El sistema genera automáticamente las siguientes gráficas:

### 1. Matriz de Confusión

Archivo:

```text
img/matriz_confusion.png
```

Permite observar el desempeño de clasificación del modelo.

### 2. Tráfico por Hora

Archivo:

```text
img/trafico_por_hora.png
```

Muestra la distribución de solicitudes a lo largo del día.

### 3. Distribución de Códigos HTTP

Archivo:

```text
img/codigos_estado.png
```

Permite identificar los códigos de respuesta más frecuentes.

### 4. Distribución de Anomalías

Archivo:

```text
img/distribucion_anomalias.png
```

Muestra la proporción entre registros normales y anómalos.

---

## Conclusiones

Se desarrolló exitosamente un pipeline de Big Data para la detección de anomalías en registros de servidores. El sistema permitió generar datos, almacenarlos en Hadoop HDFS y aplicar un modelo de clasificación con un desempeño superior al 98% de exactitud.

Los resultados demuestran que la combinación de almacenamiento distribuido y técnicas de Machine Learning constituye una solución efectiva para el monitoreo y análisis de registros de gran volumen.

---

## Trabajo Futuro

- Integrar Apache Hive para consultas analíticas.
- Incorporar Apache Spark para procesamiento distribuido.
- Implementar análisis en tiempo real.
- Desarrollar un dashboard interactivo para monitoreo continuo.
- Evaluar otros algoritmos de clasificación y detección de anomalías.

---

## Autor

Proyecto desarrollado para la asignatura de Big Data.# Proyecto Big Data: Detección de anomalías en logs de servidores

## Descripción
Este proyecto implementa un pipeline de Big Data para analizar logs de servidores y detectar anomalías mediante un modelo predictivo.

## Tecnologías utilizadas
- Python 3
- Pandas
- Scikit-learn
- Matplotlib
- Hadoop HDFS
- GitHub

## Estructura del proyecto
```text
proyecto_big_data_logs/
├── data/
│   └── logs_servidor.csv
├── src/
│   ├── generar_dataset.py
│   └── modelo.py
├── img/
│   ├── matriz_confusion.png
│   ├── trafico_por_hora.png
│   ├── codigos_estado.png
│   └── distribucion_anomalias.png
└── README.md
