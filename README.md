MARKDOWN 

# HOL1 - Lambda + S3 + Athena

## Descripción

Este Hands-On Lab tiene como objetivo construir un flujo básico de data engineering usando servicios serverless de AWS.

El proyecto consiste en:

1. Leer un archivo CSV almacenado en Amazon S3.
2. Procesar el archivo usando AWS Lambda.
3. Convertir cada fila del CSV en un archivo JSON.
4. Guardar los archivos JSON en otro bucket S3.
5. Consultar los datos usando Amazon Athena.

---

# Arquitectura

```text
sample_users.csv
        ↓
Amazon S3 (Input Bucket)
        ↓
AWS Lambda
        ↓
JSON Files
        ↓
Amazon S3 (Output Bucket)
        ↓
Amazon Athena
        ↓
SQL Queries

Servicios AWS utilizados:
AWS Lambda
Amazon S3
Amazon Athena
IAM

Buckets utilizados:

Input Bucket
	bld-tseed-workshop-input-semillero-2026-q2c

Archivo utilizado:

	sample_users.csv

Output Bucket;
	bld-tseed-workshop-output-semillero-2026-q2c

Carpeta de salida:

	Ricardo_Sandoval/

Estructura del proyecto
s2026q2c-hol1-rsandoval/
│
├── lambda/
│   └── lambda_function.py
│
├── athena/
│   └── queries.sql
│
├── screenshots/
│
└── README.md
Funcionamiento de Lambda

La función Lambda realiza las siguientes tareas:

Lee el archivo sample_users.csv desde el bucket de entrada.
Procesa cada fila usando Python.
Convierte cada registro en formato JSON.
Genera un archivo JSON por usuario.
Guarda los archivos en el bucket de salida.

Ejemplo:

{
  "user_id": "1",
  "name": "Ana Ruiz",
  "country": "Perú"
}
Configuración Athena

Se creó una tabla externa en Athena para consultar los archivos JSON almacenados en S3.

Ejemplo de consulta:

SELECT *
FROM users_json;
Resultados

El laboratorio permitió:

Automatizar procesamiento CSV → JSON.
Utilizar arquitectura serverless.
Consultar archivos JSON usando SQL con Athena.
Integrar servicios AWS orientados a data engineering.

Screenshots

Las evidencias del laboratorio se encuentran en la carpeta:

screenshots/

Incluyen:

Lambda ejecutándose correctamente.
Archivos JSON generados en S3.
Queries ejecutadas en Athena.
Resultados obtenidos.

Autor

Ricardo Sandoval
Semillero Q2C 2026
