import sqlite3
import pandas as pd
import os

DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), 'guardian.db'))

def get_connection():
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(f"Database not found at {DB_PATH}")
    return sqlite3.connect(DB_PATH)

def get_order_context(order_id):
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM orders WHERE order_id = ?", conn, params=(order_id,))
    conn.close()
    return df.iloc[0].to_dict() if not df.empty else None

def get_customer_history(customer_id):
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM orders WHERE customer_id = ? ORDER BY created_at DESC", conn, params=(customer_id,))
    conn.close()
    return df.to_dict(orient="records")

def get_device_history(device_id):
    conn = get_connection()
    df = pd.read_sql("SELECT customer_id, order_id, created_at, amount FROM orders WHERE device_id = ?", conn, params=(device_id,))
    conn.close()
    return df.to_dict(orient="records")

def get_address_history(address_id):
    conn = get_connection()
    df = pd.read_sql("SELECT customer_id, order_id, created_at, amount FROM orders WHERE address_id = ?", conn, params=(address_id,))
    conn.close()
    return df.to_dict(orient="records")

def get_payment_history(payment_id):
    conn = get_connection()
    df = pd.read_sql("SELECT customer_id, order_id, created_at, amount FROM orders WHERE payment_id = ?", conn, params=(payment_id,))
    conn.close()
    return df.to_dict(orient="records")

def get_delivery_history(order_id):
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM delivery_events WHERE order_id = ? ORDER BY timestamp ASC", conn, params=(order_id,))
    conn.close()
    return df.to_dict(orient="records")

def get_return_history(order_id):
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM returns WHERE order_id = ?", conn, params=(order_id,))
    conn.close()
    return df.to_dict(orient="records")

def get_refund_history(order_id):
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM refunds WHERE order_id = ?", conn, params=(order_id,))
    conn.close()
    return df.to_dict(orient="records")

def get_chargeback_history(order_id):
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM chargebacks WHERE order_id = ?", conn, params=(order_id,))
    conn.close()
    return df.to_dict(orient="records")

def get_evidence_context(order_id):
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM evidence WHERE order_id = ?", conn, params=(order_id,))
    conn.close()
    return df.to_dict(orient="records")

def get_abuse_ring_context(customer_id):
    conn = get_connection()
    df = pd.read_sql("""
        SELECT r.* 
        FROM abuse_rings r
        JOIN abuse_ring_members m ON r.ring_id = m.ring_id
        WHERE m.customer_id = ?
    """, conn, params=(customer_id,))
    conn.close()
    return df.iloc[0].to_dict() if not df.empty else None

def get_related_accounts_by_device(device_id):
    conn = get_connection()
    df = pd.read_sql("SELECT DISTINCT customer_id FROM orders WHERE device_id = ?", conn, params=(device_id,))
    conn.close()
    return df['customer_id'].tolist()
