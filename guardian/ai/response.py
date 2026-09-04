def generate_recommendation(ai_analysis, evidence, exposure, order_status):
    """
    Transparent decision policy converting model probabilities and evidence into actions.
    """
    fraud_prob = ai_analysis.get('fraud_probability', 0)
    risk_level = ai_analysis.get('risk_level', 'LOW')
    ev_score = evidence.get('readiness_score', 1.0)
    
    rec = {
        "action": "APPROVE",
        "priority": "LOW",
        "reason": "Risk within normal parameters."
    }
    
    if risk_level == "CRITICAL":
        rec['priority'] = "URGENT"
        if ev_score < 1.0:
            rec['action'] = "MANUAL REVIEW"
            rec['reason'] = "Critical risk detected with incomplete evidence."
        else:
            rec['action'] = "HOLD"
            rec['reason'] = "Critical risk detected. Recommend holding transaction."
            
    elif risk_level == "HIGH":
        rec['priority'] = "HIGH"
        rec['action'] = "MANUAL REVIEW"
        rec['reason'] = "High risk detected. Human verification required."
        
    elif risk_level == "MEDIUM":
        rec['priority'] = "NORMAL"
        rec['action'] = "MONITOR"
        rec['reason'] = "Elevated risk. Monitor for future abuse."
        
    return rec
