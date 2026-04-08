# API Specification

## Endpoints

### POST /api/search/upload
Upload an image for similarity search

**Request:**
```json
{
  "image": "<base64_or_file>"
}
```

**Response:**
```json
{
  "status": "success",
  "results": [
    {
      "product_id": "123",
      "name": "Blue Dress",
      "similarity_score": 0.92,
      "price": 49.99,
      "purchase_url": "https://..."
    }
  ]
}
```

### GET /api/products/{product_id}
Get product details

**Response:**
```json
{
  "id": "123",
  "name": "Blue Dress",
  "description": "...",
  "price": 49.99,
  "images": ["..."],
  "purchase_links": ["..."]
}
```

### POST /api/search/text-image
Combined text and image search

**Request:**
```json
{
  "query": "blue dress",
  "image": "<base64>"
}
```
