# 📘 Assignment: FastAPI REST APIs

## 🎯 Objective

Learn how to build and test REST APIs using the FastAPI framework by creating a simple item management service.

## 📝 Tasks

### 🛠️ Define API Endpoints

#### Description

Create a FastAPI application with endpoints for listing items, retrieving a single item, creating new items, updating existing items, and deleting items.

#### Requirements
Completed program should:

- Define a FastAPI app in `starter-code.py`.
- Use a Pydantic model to validate item data.
- Provide a `GET /items/` endpoint that returns all items.
- Provide a `GET /items/{item_id}` endpoint that returns a single item by ID.
- Provide a `POST /items/` endpoint that creates a new item.
- Provide a `PUT /items/{item_id}` endpoint that updates an existing item.
- Provide a `DELETE /items/{item_id}` endpoint that removes an item.
- Return appropriate success or error responses using HTTP status codes.

### 🛠️ Test the API

#### Description

Run the FastAPI app locally and verify the endpoints using the built-in Swagger UI or HTTP client.

#### Requirements
Completed program should:

- Start the app with Uvicorn.
- Use `http://127.0.0.1:8000/docs` to open the Swagger UI.
- Confirm the API can create, read, update, and delete items.
- Show example request/response behavior in the app documentation.
