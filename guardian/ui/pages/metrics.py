import streamlit as st
import json
import os

def render():
    st.title("Model Performance & Evaluation Center")
    st.markdown("⚠️ **Final metrics are calculated on the held-out TEST set.**")
    
    models_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'models'))
    models = ["transaction_fraud", "delivery_failure", "return_abuse", "chargeback"]
    
    if not os.path.exists(models_dir):
        st.error("Model artifacts not found. Please run the AI pipeline.")
        return
        
    for m in models:
        meta_path = os.path.join(models_dir, f"{m}_v1.json")
        if os.path.exists(meta_path):
            with open(meta_path, "r") as f:
                meta = json.load(f)
                
            with st.expander(f"🧠 {meta['model_name'].title()} ({meta['version']})", expanded=(m=="transaction_fraud")):
                st.write(f"**Last Trained:** {meta['timestamp']}")
                st.write(f"**Features Used:** {len(meta['features'])} ({', '.join(meta['features'][:3])}...)")
                
                c1, c2, c3, c4 = st.columns(4)
                metrics = meta['metrics']
                c1.metric("Precision", f"{metrics['precision']:.1%}")
                c2.metric("Recall", f"{metrics['recall']:.1%}")
                c3.metric("F1 Score", f"{metrics['f1']:.1%}")
                c4.metric("ROC-AUC", f"{metrics['roc_auc']:.1%}")
                
                st.markdown("### Financial Impact")
                fc1, fc2 = st.columns(2)
                fc1.metric("False Positive Cost", f"₹{metrics['fp_cost']}")
                fc2.metric("False Negative Exposure", f"₹{metrics['fn_exposure']}")
                
        else:
            st.warning(f"Model metadata for {m} not found.")
