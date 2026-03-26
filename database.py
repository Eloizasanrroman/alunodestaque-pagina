import psycopg2
import os

def get_connection():
    conn = psycopg2.connect(
        host=os.environ['DB_HOST'],
        database=os.environ['DB_NAME'],
        user=os.environ['DB_USER'],
        password=os.environ['DB_PASSWORD'],
        sslmode=os.environ['SSLMODE'],
        pgchannelbinding=os.environ['PGCHANNELBINDING']
    )
    return conn