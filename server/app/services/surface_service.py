from typing import Dict
import numpy as np
import cv2
from skimage import feature

# Service layer to classify court surfaces using OpenCV and scikit-image

def classify_surface_from_bytes(image_bytes: bytes) -> Dict[str, str]:
    # Minimal placeholder implementation
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    if img is None:
        return {"surface": "unknown"}
    # Example feature extraction (placeholder)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = feature.canny(gray)
    edge_density = float(edges.sum()) / (edges.size + 1e-9)
    if edge_density > 0.01:
        surface = "turf"
    else:
        surface = "grass"
    return {"surface": surface, "edge_density": str(edge_density)}
