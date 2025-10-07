# Field Hockey Predictive Strategies: Architecture Overview

## System Workflow

1. **Environmental Data Ingestion**
   - Endpoint: `POST /api/v1/data/ingest`
   - Accepts: Temperature, humidity, and other environmental parameters.

2. **Image Processing Service**
   - Endpoint: `POST /api/v1/surface/classify`
   - Accepts: Uploaded image of the court surface.
   - Uses: Computer vision libraries (OpenCV, scikit-image) to classify the surface type.

3. **Predictive Model**
   - Consumes: Both environmental data and classified surface type.
   - Output: Predicts optimal field hockey strategies based on combined inputs.

## Data Flow
- Environmental and image data are processed independently, then merged for prediction.
- All backend logic is separated into service and API router layers for maintainability.
