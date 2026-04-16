import sqlite3
import json

DB_FILE = 'blockchain_ledger.db'

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS blocks (
            block_index INTEGER PRIMARY KEY,
            timestamp REAL,
            patient_data TEXT,
            previous_hash TEXT,
            hash TEXT
        )
    ''')
    conn.commit()
    conn.close()

def insert_block(block):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        INSERT INTO blocks (block_index, timestamp, patient_data, previous_hash, hash)
        VALUES (?, ?, ?, ?, ?)
    ''', (block.index, block.timestamp, json.dumps(block.patient_data), block.previous_hash, block.hash))
    conn.commit()
    conn.close()

def get_all_blocks():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('SELECT * FROM blocks ORDER BY block_index ASC')
    rows = c.fetchall()
    conn.close()
    return rows