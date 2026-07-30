# AI-Assisted Box Selection System

## Project Overview

This project is a Django REST Framework application that recommends the most suitable shipping box for an e-commerce order.

Each product has dimensions and weight.

Each box has internal dimensions, maximum weight capacity, and cost.

The system selects the cheapest box that can safely accommodate the order.

---

## Features

- Product Management API
- Box Management API
- Order Management API
- Shipping Box Recommendation API
- Django Admin Panel
- Automated Test Cases

---

## Technologies Used

- Python 3
- Django
- Django REST Framework
- SQLite
- Postman

---

## Project Structure

```
box_selection_system/
│
├── config/
├── shipping/
├── manage.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Apply Migrations

```bash
python manage.py migrate
```

Run Server

```bash
python manage.py runserver
```

---

## API Endpoints

### Products

GET

```
/api/products/
```

POST

```
/api/products/
```

---

### Boxes

GET

```
/api/boxes/
```

POST

```
/api/boxes/
```

---

### Orders

GET

```
/api/orders/
```

POST

```
/api/orders/
```

---

### Recommendation

POST

```
/api/recommend-box/
```

Request

```json
{
    "order_id": 1
}
```

Response

```json
{
    "recommended_box": {
        "id": 2,
        "name": "Medium Box",
        "cost": "80.00"
    }
}
```

---

## Recommendation Logic

The recommendation process follows these steps:

1. Retrieve all products in the order.
2. Calculate:
   - Maximum Length
   - Maximum Width
   - Maximum Height
   - Total Weight
3. Filter all boxes that satisfy:
   - Internal Length >= Required Length
   - Internal Width >= Required Width
   - Internal Height >= Required Height
   - Maximum Weight >= Total Weight
4. Sort the suitable boxes by cost.
5. Return the cheapest suitable box.

---

## Testing

Run:

```bash
python manage.py test
```

---

## Author

Aryan Bhoir