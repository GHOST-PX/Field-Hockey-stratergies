from typing import Dict, Any

# Phase 2: small heuristic predictive service

def predict(environmental: Dict[str, Any]) -> Dict[str, Any]:
    # Expect keys: temperature, humidity, surface (optional)
    temp = float(environmental.get("temperature", 20.0))
    humidity = float(environmental.get("humidity", 50.0))
    surface = environmental.get("surface", "unknown")

    # Simple heuristic: if turf and low humidity favor faster play
    if surface == "turf" and humidity < 60 and temp > 10:
        style = "fast-attack"
    elif surface == "grass" and humidity >= 60:
        style = "controlled-possession"
    else:
        style = "balanced"

    score = {
        "temperature": temp,
        "humidity": humidity,
        "surface": surface,
        "confidence": 0.7,
        "recommended_style": style,
    }
    return score
