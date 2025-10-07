from typing import Any

import numpy as np
import cv2
from skimage.feature import greycomatrix, greycoprops


class CourtClassifier:
    """Classifier for court surfaces using simple texture analysis.

    This implementation extracts basic GLCM texture features (contrast, homogeneity, energy)
    using scikit-image and uses a small heuristic to map feature values to a surface type.
    It is intended as a robust, import-ready stub until a trained model is integrated.
    """

    def __init__(self, model: Any | None = None) -> None:
        # placeholder for future model loading
        self.model = model

    def classify_surface_from_texture(self, image_data: bytes) -> str:
        """Classify a surface by computing texture features from image bytes.

        Parameters
        ----------
        image_data : bytes
            Raw image bytes uploaded by the client.

        Returns
        -------
        str
            One of: 'Water-based Turf', 'Sand-dressed Turf', 'Dry-turf'.
        """
        # Decode bytes to grayscale image
        nparr = np.frombuffer(image_data, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_GRAYSCALE)
        if img is None:
            return "Dry-turf"

        # Resize to a reasonable fixed size for stable GLCM computation
        try:
            img = cv2.resize(img, (256, 256), interpolation=cv2.INTER_AREA)
        except Exception:
            pass

        # Ensure image is uint8
        if img.dtype != np.uint8:
            img = img.astype(np.uint8)

        # Compute GLCM (gray level co-occurrence matrix)
        # Use levels=256 for uint8 images; distances and angles tuned for small-scale texture
        glcm = greycomatrix(img, distances=[1], angles=[0], levels=256, symmetric=True, normed=True)

        # Extract properties
        contrast = float(greycoprops(glcm, "contrast")[0, 0])
        homogeneity = float(greycoprops(glcm, "homogeneity")[0, 0])
        energy = float(greycoprops(glcm, "energy")[0, 0])

        # Simple heuristic mapping to surface types (tunable thresholds)
        # - Water-based turf: smoother surface -> lower contrast, higher energy
        # - Sand-dressed turf: rougher -> higher contrast
        # - Dry-turf: default fallback
        if energy > 0.2 and contrast < 100:
            return "Water-based Turf"
        if contrast > 150:
            return "Sand-dressed Turf"
        return "Dry-turf"

