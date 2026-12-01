# Flight Test Records API

A small FastAPI practice project (Step 6 of my AI engineering stack).
It stores flight-practice test records in memory and supports all four CRUD methods.

| Method | Path | What it does |
|---|---|---|
| GET | /flight_test | List all records (internal notes hidden with `response_model`) |
| GET | /flight_test/{id} | Get one record, or 404 |
| POST | /flight_test | Add a record (validates fields, duration must be above 0) |
| PUT | /flight_test/{id} | Replace test name and duration, or 404 |
| DELETE | /flight_test/{id} | Remove a record, or 404 |

## Run it

    pip install fastapi uvicorn
    uvicorn flight_api:app --reload

Then open http://127.0.0.1:8000/docs to test every route.

Note: data lives in a Python list, so it resets whenever the server restarts.
A real database comes later in the stack.