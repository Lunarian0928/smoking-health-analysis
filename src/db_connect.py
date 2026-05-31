# src/db_connect.py
import os
import pymysql
from pymongo import MongoClient

def get_mysql_connection():
    """
    MySQL 데이터베이스에 연결하고 connection 객체를 반환합니다.
    """
    conn = pymysql.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE"),
        port=int(os.getenv("MYSQL_PORT", 3306)),
        cursorclass=pymysql.cursors.DictCursor
    )
    return conn

def get_mongo_collection(db_name, collection_name):
    """
    MongoDB 컬렉션 객체를 반환합니다.
    """
    connection_string = os.getenv("MONGO_URI")
    client = MongoClient(connection_string)
    db = client[db_name]
    return db[collection_name]