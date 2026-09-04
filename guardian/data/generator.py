import os
import random
import datetime
import pandas as pd
import sqlite3

# Set fixed seed for reproducibility
SEED = 42
random.seed(SEED)

def generate_data():
    print("Initializing Phase 2 Synthetic Data Generation...")
    
    # ---------------------------------------------------------
    # 1. PARAMETERS & STRUCTURES
    # ---------------------------------------------------------
    NUM_CUSTOMERS = 5000
    NUM_MERCHANTS = 150
    NUM_PRODUCTS = 1000
    NUM_DEVICES = 4000
    NUM_ADDRESSES = 6000
    NUM_PAYMENTS = 8000
    NUM_ORDERS = 12000
    NUM_RINGS = 20
    
    # Time window: last 18 months
    end_date = datetime.datetime.now()
    start_date = end_date - datetime.timedelta(days=540)
    
    def random_date(start=start_date, end=end_date):
        return start + datetime.timedelta(seconds=random.randint(0, int((end - start).total_seconds())))
        
    print("Generating Entities...")
    
    # ---------------------------------------------------------
    # 2. MERCHANTS
    # ---------------------------------------------------------
    categories = ["Electronics", "Mobile Phones", "Laptops", "Fashion", "Beauty", "Home", "Kitchen", "Sports", "Books"]
    merchants = []
    for i in range(1, NUM_MERCHANTS + 1):
        mid = f"M-{i:04d}"
        if i == 1: mid = "M-NOVA" # Golden Demo merchant
        merchants.append({
            "merchant_id": mid,
            "merchant_name": f"Merchant {i}",
            "category": random.choice(categories),
            "account_created_at": random_date(start_date, start_date + datetime.timedelta(days=365)).isoformat(),
            "seller_rating": round(random.uniform(3.5, 5.0), 1)
        })
    df_merchants = pd.DataFrame(merchants)
    
    # ---------------------------------------------------------
    # 3. PRODUCTS
    # ---------------------------------------------------------
    products = []
    for i in range(1, NUM_PRODUCTS + 1):
        pid = f"P-{i:05d}"
        tier = random.choices(["LOW", "MID", "HIGH"], weights=[0.5, 0.4, 0.1])[0]
        if tier == "LOW": price = random.randint(199, 2000)
        elif tier == "MID": price = random.randint(2000, 20000)
        else: price = random.randint(20000, 150000)
        
        # Golden Demo products
        if i == 1:
            pid = "P-SMARTPHONE"
            price = 79999
            tier = "HIGH"
        elif i == 2:
            pid = "P-HEADPHONES"
            price = 2499
            tier = "MID"
        elif i == 3:
            pid = "P-BUDGET"
            price = 24999
            tier = "MID"
            
        products.append({
            "product_id": pid,
            "merchant_id": random.choice(merchants)["merchant_id"],
            "product_name": f"Product {i}",
            "category": random.choice(categories),
            "price": price,
            "cost": int(price * random.uniform(0.5, 0.8)),
            "rating": round(random.uniform(3.0, 5.0), 1)
        })
    df_products = pd.DataFrame(products)
    
    # ---------------------------------------------------------
    # 4. CUSTOMERS, PROFILES & GROUND TRUTH
    # ---------------------------------------------------------
    profiles = ["NORMAL", "HIGH_VALUE", "NEW_CUSTOMER", "SUSPICIOUS", "RETURN_ABUSER", "CHARGEBACK_ABUSER"]
    # 85% normal/good, 15% suspicious/abuse
    weights = [0.70, 0.10, 0.05, 0.05, 0.05, 0.05]
    
    customers = []
    for i in range(1, NUM_CUSTOMERS + 1):
        cid = f"C-{i:05d}"
        prof = random.choices(profiles, weights=weights)[0]
        
        # Golden Demo customers
        if i == 1: cid, prof = "C-18291", "NORMAL"
        elif i == 2: cid, prof = "C-10001", "NORMAL"
        elif i == 3: cid, prof = "C-SUSP", "SUSPICIOUS"
        
        is_new = (prof == "NEW_CUSTOMER")
        created = random_date(start_date, end_date) if not is_new else random_date(end_date - datetime.timedelta(days=30), end_date)
        
        customers.append({
            "customer_id": cid,
            "name": f"Customer {i}",
            "account_created_at": created.isoformat(),
            "customer_segment": prof,
            "transaction_fraud_label": "ABUSE" if prof == "SUSPICIOUS" else "LEGITIMATE",
            "return_abuse_label": "ABUSE" if prof == "RETURN_ABUSER" else "LEGITIMATE",
            "chargeback_abuse_label": "ABUSE" if prof == "CHARGEBACK_ABUSER" else "LEGITIMATE"
        })
    df_customers = pd.DataFrame(customers)
    
    # ---------------------------------------------------------
    # 5. DEVICES, ADDRESSES, PAYMENTS
    # ---------------------------------------------------------
    devices = [{"device_id": f"DEV-{i:05d}", "device_type": random.choice(["Android", "iOS", "Windows", "Mac"])} for i in range(1, NUM_DEVICES + 1)]
    addresses = [{"address_id": f"ADDR-{i:05d}", "city": random.choice(["Chennai", "Bengaluru", "Mumbai", "Delhi", "Pune", "Kolkata"])} for i in range(1, NUM_ADDRESSES + 1)]
    payments = [{"payment_id": f"PAY-{i:05d}", "payment_type": random.choice(["UPI", "CARD", "COD", "NETBANKING"])} for i in range(1, NUM_PAYMENTS + 1)]
    
    df_devices = pd.DataFrame(devices)
    df_addresses = pd.DataFrame(addresses)
    df_payments = pd.DataFrame(payments)
    
    # ---------------------------------------------------------
    # 6. ABUSE RINGS
    # ---------------------------------------------------------
    abuse_rings = []
    abuse_ring_members = []
    suspicious_cids = [c["customer_id"] for c in customers if c["customer_segment"] == "SUSPICIOUS"]
    
    # Golden Demo specific ring
    abuse_rings.append({"ring_id": "RING-001", "ring_type": "SHARED_DEVICE", "risk_level": "CRITICAL", "estimated_exposure": 98400})
    abuse_ring_members.append({"ring_id": "RING-001", "customer_id": "C-SUSP"})
    
    for i in range(2, NUM_RINGS + 1):
        rid = f"RING-{i:03d}"
        abuse_rings.append({"ring_id": rid, "ring_type": random.choice(["SHARED_DEVICE", "SHARED_ADDRESS", "SHARED_PAYMENT"]), "risk_level": "HIGH", "estimated_exposure": random.randint(10000, 200000)})
        members = random.sample(suspicious_cids, k=random.randint(3, 8))
        for m in members:
            abuse_ring_members.append({"ring_id": rid, "customer_id": m})
            
    df_abuse_rings = pd.DataFrame(abuse_rings)
    df_abuse_ring_members = pd.DataFrame(abuse_ring_members)

    # Pre-map entities for quick access
    prod_map = {p['product_id']: p for p in products}
    cust_map = {c['customer_id']: c for c in customers}
    
    # Ensure Golden Demo shared device logic
    demo_device = "DEV-00027"
    demo_address = "ADDR-00009"
    
    # ---------------------------------------------------------
    # 7. ORDERS & TRANSACTIONS
    # ---------------------------------------------------------
    print("Generating Orders...")
    orders = []
    transactions = []
    shipments = []
    delivery_events = []
    returns = []
    refunds = []
    chargebacks = []
    evidence = []
    
    for i in range(1, NUM_ORDERS + 1):
        oid = f"ORD-{i:05d}"
        
        # Select customer
        # 10% chance to be suspicious if they exist, else random
        if random.random() < 0.1 and suspicious_cids:
            cid = random.choice(suspicious_cids)
        else:
            cid = random.choice(customers)["customer_id"]
            
        c = cust_map[cid]
        prof = c["customer_segment"]
        
        # Golden Demo Overrides
        if i == 1: oid, cid, pid, prof = "ORD-82921", "C-18291", "P-SMARTPHONE", "NORMAL"
        elif i == 2: oid, cid, pid, prof = "ORD-10001", "C-10001", "P-HEADPHONES", "NORMAL"
        elif i == 3: oid, cid, pid, prof = "ORD-82999", "C-SUSP", "P-BUDGET", "SUSPICIOUS"
        else:
            if prof == "HIGH_VALUE": pid = random.choice([p for p in products if p['price'] >= 20000])["product_id"]
            else: pid = random.choice(products)["product_id"]
            
        p = prod_map[pid]
        
        # Assign Device/Address/Payment
        # Normal customers mostly stick to 1 device/address. Suspicious share.
        if prof == "SUSPICIOUS":
            did = demo_device if random.random() < 0.5 else random.choice(devices)["device_id"]
            aid = demo_address if random.random() < 0.5 else random.choice(addresses)["address_id"]
        else:
            did = random.choice(devices)["device_id"]
            aid = random.choice(addresses)["address_id"]
            
        payid = random.choice(payments)["payment_id"]
        
        created_dt = random_date(datetime.datetime.fromisoformat(c["account_created_at"]), end_date)
        
        # Determine statuses based on profile
        risk_score = random.randint(1, 20)
        risk_status = "LOW"
        guardian_decision = "APPROVE"
        order_status = "COMPLETED"
        delivery_failure_label = "LEGITIMATE"
        
        if prof == "SUSPICIOUS":
            risk_score = random.randint(85, 99)
            risk_status = "CRITICAL"
            guardian_decision = "MANUAL REVIEW"
            if random.random() < 0.8:
                order_status = "PROCESSING" # Stuck in review
        elif prof == "CHARGEBACK_ABUSER":
            risk_score = random.randint(50, 80)
            risk_status = "HIGH"
        
        order = {
            "order_id": oid,
            "customer_id": cid,
            "merchant_id": p["merchant_id"],
            "product_id": pid,
            "device_id": did,
            "address_id": aid,
            "payment_id": payid,
            "quantity": 1,
            "unit_price": p["price"],
            "amount": p["price"],
            "created_at": created_dt.isoformat(),
            "order_status": order_status,
            "payment_status": "PAID",
            "shipment_status": "PENDING",
            "delivery_status": "N/A",
            "delivery_attempts": 0,
            "return_status": "NONE",
            "refund_status": "NONE",
            "chargeback_status": "NONE",
            "guardian_decision": guardian_decision,
            "risk_status": risk_status,
            "risk_score": risk_score
        }
        
        # Transaction
        tx_status = "SUCCESS" if order["payment_status"] == "PAID" else "FAILED"
        transactions.append({
            "transaction_id": f"TX-{oid}",
            "order_id": oid,
            "customer_id": cid,
            "merchant_id": p["merchant_id"],
            "amount": order["amount"],
            "transaction_time": (created_dt + datetime.timedelta(minutes=random.randint(1,5))).isoformat(),
            "transaction_status": tx_status
        })
        
        if order_status == "PROCESSING":
            orders.append(order)
            continue
            
        # ---------------------------------------------------------
        # SHIPMENTS & DELIVERY
        # ---------------------------------------------------------
        order["shipment_status"] = "SHIPPED"
        order["delivery_status"] = "IN_TRANSIT"
        
        sid = f"SHP-{oid}"
        ship_dt = created_dt + datetime.timedelta(days=random.randint(1,3))
        shipments.append({
            "shipment_id": sid,
            "order_id": oid,
            "carrier": random.choice(["NovaExpress", "QuickShip", "IndiaLogistics"]),
            "tracking_id": f"TRK-{oid}",
            "created_at": ship_dt.isoformat(),
            "shipment_status": "DELIVERED"
        })
        
        delivery_events.append({"order_id": oid, "shipment_id": sid, "timestamp": ship_dt.isoformat(), "event_type": "SHIPMENT_CREATED"})
        delivery_events.append({"order_id": oid, "shipment_id": sid, "timestamp": (ship_dt + datetime.timedelta(days=1)).isoformat(), "event_type": "IN_TRANSIT"})
        
        # Delivery attempts
        attempts = 0
        del_dt = ship_dt + datetime.timedelta(days=2)
        
        if random.random() < 0.15: # 15% fail at least once
            attempts = 1
            delivery_failure_label = "LEGITIMATE"
            delivery_events.append({"order_id": oid, "shipment_id": sid, "timestamp": del_dt.isoformat(), "event_type": "DELIVERY_ATTEMPTED"})
            delivery_events.append({"order_id": oid, "shipment_id": sid, "timestamp": del_dt.isoformat(), "event_type": "DELIVERY_FAILED", "reason": "CUSTOMER_UNAVAILABLE"})
            del_dt = del_dt + datetime.timedelta(days=1)
            
            if random.random() < 0.2: # 20% of those fail a second time
                attempts = 2
                delivery_events.append({"order_id": oid, "shipment_id": sid, "timestamp": del_dt.isoformat(), "event_type": "DELIVERY_ATTEMPTED"})
                delivery_events.append({"order_id": oid, "shipment_id": sid, "timestamp": del_dt.isoformat(), "event_type": "DELIVERY_FAILED", "reason": "PHONE_UNREACHABLE"})
                del_dt = del_dt + datetime.timedelta(days=1)
                
                if random.random() < 0.5: # 50% of those fail 3rd time
                    attempts = 3
                    delivery_failure_label = "SUSPICIOUS"
                    delivery_events.append({"order_id": oid, "shipment_id": sid, "timestamp": del_dt.isoformat(), "event_type": "DELIVERY_ATTEMPTED"})
                    delivery_events.append({"order_id": oid, "shipment_id": sid, "timestamp": del_dt.isoformat(), "event_type": "DELIVERY_FAILED", "reason": "ADDRESS_ISSUE"})
                    order["delivery_status"] = "FAILED"
                    order["order_status"] = "REFUNDED"
                    order["refund_status"] = "PROCESSED"
                    
                    refunds.append({
                        "refund_id": f"REF-{oid}",
                        "order_id": oid,
                        "refund_amount": order["amount"],
                        "requested_at": del_dt.isoformat(),
                        "refund_status": "PROCESSED"
                    })
        
        order["delivery_attempts"] = attempts
        if attempts < 3:
            order["delivery_status"] = "DELIVERED"
            delivery_events.append({"order_id": oid, "shipment_id": sid, "timestamp": del_dt.isoformat(), "event_type": "DELIVERED"})
            
        # ---------------------------------------------------------
        # RETURNS
        # ---------------------------------------------------------
        is_return = False
        if order["delivery_status"] == "DELIVERED" and (random.random() < 0.05 or prof == "RETURN_ABUSER"):
            is_return = True
            ret_dt = del_dt + datetime.timedelta(days=random.randint(1,10))
            order["return_status"] = "APPROVED"
            order["order_status"] = "REFUNDED"
            order["refund_status"] = "PROCESSED"
            
            returns.append({
                "return_id": f"RET-{oid}",
                "order_id": oid,
                "customer_id": cid,
                "product_id": pid,
                "requested_at": ret_dt.isoformat(),
                "reason": "DEFECTIVE" if prof == "RETURN_ABUSER" else "CHANGED_MIND",
                "return_status": "APPROVED",
                "abuse_label": "ABUSE" if prof == "RETURN_ABUSER" else "LEGITIMATE"
            })
            refunds.append({
                "refund_id": f"REF-{oid}",
                "order_id": oid,
                "refund_amount": order["amount"],
                "requested_at": ret_dt.isoformat(),
                "refund_status": "PROCESSED"
            })
            
        # ---------------------------------------------------------
        # CHARGEBACKS & EVIDENCE
        # ---------------------------------------------------------
        if order["delivery_status"] == "DELIVERED" and not is_return and (random.random() < 0.01 or prof == "CHARGEBACK_ABUSER"):
            cb_dt = del_dt + datetime.timedelta(days=random.randint(15,45))
            order["chargeback_status"] = "OPEN"
            chargebacks.append({
                "chargeback_id": f"CB-{oid}",
                "order_id": oid,
                "customer_id": cid,
                "amount": order["amount"],
                "created_at": cb_dt.isoformat(),
                "reason_code": "PRODUCT_NOT_RECEIVED" if prof == "CHARGEBACK_ABUSER" else "FRAUDULENT_TRANSACTION",
                "status": "OPEN",
                "evidence_status": "GAPS_DETECTED" if prof == "CHARGEBACK_ABUSER" else "COMPLETE"
            })
            
            evidence.append({"evidence_id": f"EV1-{oid}", "order_id": oid, "chargeback_id": f"CB-{oid}", "evidence_type": "ORDER_CONFIRMATION", "available": True})
            evidence.append({"evidence_id": f"EV2-{oid}", "order_id": oid, "chargeback_id": f"CB-{oid}", "evidence_type": "PAYMENT_CONFIRMATION", "available": True})
            
            if prof == "CHARGEBACK_ABUSER":
                evidence.append({"evidence_id": f"EV3-{oid}", "order_id": oid, "chargeback_id": f"CB-{oid}", "evidence_type": "DELIVERY_PROOF", "available": False})
            else:
                evidence.append({"evidence_id": f"EV3-{oid}", "order_id": oid, "chargeback_id": f"CB-{oid}", "evidence_type": "DELIVERY_PROOF", "available": True})
                
        orders.append(order)
        
    df_orders = pd.DataFrame(orders)
    df_transactions = pd.DataFrame(transactions)
    df_shipments = pd.DataFrame(shipments)
    df_delivery_events = pd.DataFrame(delivery_events)
    df_returns = pd.DataFrame(returns)
    df_refunds = pd.DataFrame(refunds)
    df_chargebacks = pd.DataFrame(chargebacks)
    df_evidence = pd.DataFrame(evidence)
    
    # ---------------------------------------------------------
    # 8. DATA SPLIT (TRAIN/VAL/TEST)
    # ---------------------------------------------------------
    print("Creating Splits & Validating...")
    df_orders["split"] = random.choices(["TRAIN", "VALIDATION", "TEST"], weights=[0.7, 0.15, 0.15], k=len(df_orders))
    
    # Validation Rules
    assert not df_orders.empty
    assert not df_customers.empty
    # Integrity check: every order has a valid customer
    assert df_orders["customer_id"].isin(df_customers["customer_id"]).all()
    
    # ---------------------------------------------------------
    # 9. PERSIST TO SQLITE & CSV
    # ---------------------------------------------------------
    os.makedirs("data/raw", exist_ok=True)
    os.makedirs("data/processed", exist_ok=True)
    os.makedirs("database", exist_ok=True)
    
    print("Writing to CSVs...")
    dataframes = {
        "customers": df_customers,
        "merchants": df_merchants,
        "products": df_products,
        "devices": df_devices,
        "addresses": df_addresses,
        "payments": df_payments,
        "orders": df_orders,
        "transactions": df_transactions,
        "shipments": df_shipments,
        "delivery_events": df_delivery_events,
        "returns": df_returns,
        "refunds": df_refunds,
        "chargebacks": df_chargebacks,
        "evidence": df_evidence,
        "abuse_rings": df_abuse_rings,
        "abuse_ring_members": df_abuse_ring_members
    }
    
    db_path = "database/guardian.db"
    conn = sqlite3.connect(db_path)
    
    for name, df in dataframes.items():
        if not df.empty:
            df.to_csv(f"data/raw/{name}.csv", index=False)
            df.to_sql(name, conn, if_exists="replace", index=False)
            
    # Create indexes in SQLite
    print("Creating Indexes...")
    cur = conn.cursor()
    cur.execute("CREATE INDEX IF NOT EXISTS idx_orders_cust ON orders (customer_id)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_orders_device ON orders (device_id)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_orders_address ON orders (address_id)")
    conn.commit()
    conn.close()
    
    print("Phase 2 Synthetic Data Generation Complete.")
    
if __name__ == "__main__":
    generate_data()
