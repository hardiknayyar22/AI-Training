# Day Three

This folder contains three beginner-friendly FastAPI and SQLAlchemy practice projects.

## Projects

- problem-06-customer-order
- problem-07-employee-department
- problem-09-product-category

## Setup

1. Create the required MySQL database for the project.
2. Install the packages with `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` inside the project folder and set the database connection.
4. Open a terminal in the project folder.
5. Run `uvicorn main:app --reload`.
6. Open `http://127.0.0.1:8000/docs` to test the API.

Each project uses the database name from its own default connection string. The database tables are created when the application starts.
