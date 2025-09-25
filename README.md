# LEARN_FASTAPI_CONNECT_POSTGRES

This project is a learning exercise on how to connect FastAPI with PostgreSQL, based on the tutorial from [this YouTube video](https://www.youtube.com/watch?v=8X1mWuhmOAg).

## How to Run

1. Clone the repository:

    ```bash
    git clone <repository-url>
    cd LEARN_FASTAPI_CONNECT_POSTGRES
    ```

2. Install dependencies:

    ```bash
    pip install -r requirements.txt
    ```

3. Copy the `template.env` file to `.env` and fill in all required environment variables as instructed in the file.

4. Set up your PostgreSQL database and update the connection URL in the `.env` file.

5. Start the FastAPI server:

    ```bash
    uvicorn main:app --reload
    ```

    or

    ```bash
    fastapi dev app/main
    ```

6. Access the API documentation at [http://localhost:8000/docs](http://localhost:8000/docs).
