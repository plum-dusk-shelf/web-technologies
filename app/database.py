import psycopg2
import os
import json

def get_connection():
    return psycopg2.connect(
        host = os.getenv("POSTGRES_HOST"),
        database = os.getenv("POSTGRES_DB"),
        user = os.getenv("POSTGRES_USER"),
        password = os.getenv("POSTGRES_PASSWORD"))

def execute_db(command: str):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(command)
    result_json = []
    if cursor.description:
        #cursor.description: (Column(name='id', type_code=23), Column(name='name', type_code=25), Column(name='team_id', type_code=23), Column(name='score', type_code=23))
        #result: [(1, 'Ivan', 1, 34)]
        response_rows = cursor.fetchall()
        for row in response_rows:
            row_json = {}
            for col_i in range(len(cursor.description)):
                col = cursor.description[col_i]
                row_json[col[0]] = row[col_i]
            result_json.append(row_json)
    connection.commit()
    cursor.close()
    connection.close()
    return result_json

def init_db():
    execute_db("""
        CREATE TABLE IF NOT EXISTS teams (
        id SERIAL PRIMARY KEY,
        name TEXT NOT NULL,
        city TEXT NOT NULL,
        number_of_players INT,
        score INT
        );

        CREATE TABLE IF NOT EXISTS players (
        id SERIAL PRIMARY KEY,
        name TEXT NOT NULL, 
        team_id INT, FOREIGN KEY (team_id) REFERENCES teams(id) ON DELETE CASCADE,
        score INT
        );
                   """)

