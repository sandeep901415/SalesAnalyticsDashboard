# SalesPro – Sales Management & Analytics Dashboard

SalesPro is a full-stack sales management and analytics dashboard built using Django. It provides customer and sales management, analytics, reporting, search, pagination, CSV export, and Progressive Web App (PWA) support.

## Features

- Customer Management
  - Add customers
  - Edit customers
  - Delete customers
  - Search customers
  - Sort customers A-Z / Z-A
  - Pagination

- Sales Management
  - Add sales
  - Edit sales
  - Delete sales
  - Search sales by product
  - Pagination

- Dashboard Analytics
  - Total customers
  - Total sales
  - Total revenue
  - Monthly sales analytics
  - Product-wise sales analytics

- Reports
  - Search sales by customer or product
  - Sales pagination
  - CSV export

- Progressive Web App
  - Custom application icon
  - Web app manifest
  - Service worker
  - Installable as a desktop-style application

## Technologies Used

- Python
- Django
- SQLite
- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Progressive Web App (PWA)
- Git & GitHub

## Project Structure

```text
SalesAnalyticsDashboard/
├── backend/
├── dashboard/
├── static/
│   ├── images/
│   ├── manifest.json
│   └── service-worker.js
├── templates/
│   └── dashboard/
├── manage.py
└── requirements.txt
