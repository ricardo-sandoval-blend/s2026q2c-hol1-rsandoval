import json
import csv
import boto3
from io import StringIO

s3 = boto3.client('s3')

# Archivo CSV
INPUT_FILE = 'sample_users.csv'

# Carpeta destino
OUTPUT_PREFIX = 'Ricardo_Sandoval/'

# Buckets
INPUT_BUCKET = 'bld-tseed-workshop-input-semillero-2026-q2c'
OUTPUT_BUCKET = 'bld-tseed-workshop-output-semillero-2026-q2c'

def lambda_handler(event, context):
    try:
        # Leer archivo CSV desde S3
        response = s3.get_object(
            Bucket=INPUT_BUCKET,
            Key=INPUT_FILE
        )

        csv_content = response['Body'].read().decode('utf-8')

        # Procesar CSV
        csv_reader = csv.DictReader(StringIO(csv_content))

        for index, row in enumerate(csv_reader, start=1):

            # Convertir fila a JSON
            json_data = json.dumps(row, ensure_ascii=False)

            # Nombre del archivo JSON
            output_file = f'{OUTPUT_PREFIX}user_{index}.json'

            # Guardar JSON en bucket de salida
            s3.put_object(
                Bucket=OUTPUT_BUCKET,
                Key=output_file,
                Body=json_data,
                ContentType='application/json'
            )

            print(f'Archivo creado: {output_file}')

        return {
            'statusCode': 200,
            'body': 'Archivos JSON creados correctamente'
        }

    except Exception as e:
        print(f'Error: {str(e)}')

        return {
            'statusCode': 500,
            'body': str(e)
        }
