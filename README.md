

## Cafe Management System

A cafe product management application built with Python, FastAPI, Streamlit, and SQLite.

### About the Project

This project provides a simple interface for managing cafe products.

FastAPI handles the backend operations, SQLite stores product information, and Streamlit provides a user-friendly interface for interacting with the system.

### Features

* Display all cafe products.
* Search products by name.
* Filter products by category.
* Add new products.
* View product prices and stock.
* Display product images.
* Store product information in an SQLite database.
* Communicate with the backend through API requests.

### Product Information

Each product includes:

* Product ID
* Product name
* Price
* Category
* Stock
* Image

### API Endpoints

| Method | Endpoint |	Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/getall` | Get all products |
| GET | `/get-product/{id}`	| Get product by ID |
| GET |	`/get-category/{category}` | Get products by category |
| GET | `/search/{name}` | Search products by name |
| POST | `/add-product`	| Add a new product | 
| PUT | `/update-product`	| Update product information |
| DELETE | `/delete-product/{id}` | Delete a product |

### Technologies Used

* Python
* FastAPI
* FastAPI Offline
* Streamlit
* SQLite
* Requests

### Installation

Install the required libraries:
```bash
pip install fastapi-offline streamlit requests
```
### How to Run

First, start the FastAPI application:
```bash
uvicorn app_api:app --reload
```
Then, open another terminal and run the Streamlit application:
```bash
streamlit run app_streamlit.py
```
The Streamlit interface will open in your browser.

### Database

The project uses SQLite to store cafe product information.

The database table is named products and contains product details such as name, price, category, stock, and image.

### Project Structure
```Plaint text
Cafe_Streamlit_Project/
│
├── SRC/
│   ├── app_api.py
│   ├── app_2.py
│   ├── database.py
│   └── app_streamlit.py
│
├── Cafe.db
├── requirements.txt
└── .gitignore
```
