# System Architecture

## High-Level Overview
```
┌─────────────────┐
│   React Frontend │
└────────┬─────────┘
         │ HTTP/REST
    ┌────▼────────────┐
    │  Flask Backend   │
    │  (Image Upload)  │
    └────┬────────────┘
         │
    ┌────▼────────────────┐
    │ Image Processing    │
    │ (Feature Extraction)│
    └────┬───────────────┘
         │
    ┌────▼────────────────┐
    │ Similarity Search    │
    │ (Vector Database)    │
    └────┬───────────────┘
         │
    ┌────▼────────────────┐
    │ Product Database     │
    │ (PostgreSQL)         │
    └───���─────────────────┘
```

## Components

### Frontend (React)
- Upload interface
- Search results display
- Product detail view
- Shopping integration

### Backend (Flask/FastAPI)
- Image upload endpoint
- Feature extraction service
- Search orchestration
- API routing

### ML Pipeline
- Image preprocessing
- CNN feature extraction (ResNet/CLIP)
- Vector similarity computation
- Result ranking

### Database
- Product catalog
- Image feature vectors
- Search history
- User preferences
