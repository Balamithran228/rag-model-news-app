# Setup Instructions

Follow these steps to get the project running locally.

## 1. Clone the Repository

```bash
git clone https://github.com/Balamithran228/rag-model-news-app.git
cd rag-model-news-app
```

## 2. Create a Virtual Environment

It is recommended to use a virtual environment to manage dependencies.

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

## 3. Install Dependencies

Install the required Python packages from `requirements.txt`.

```bash
pip install -r requirements.txt
```

## 4. Configure Environment Variables

1.  Create a `.env` file in the root directory.
2.  Add your Google API Key:

```env
GOOGLE_API_KEY=your_actual_api_key_here
```

*Note: You can use `.env.example` as a template.*

## 5. Prepare the Data

Ensure the target PDF file (e.g., `news_dataset.pdf`) is placed in the root directory of the project.

## 6. Run the Application

Start the FastAPI server using `uvicorn` (usually installed with requirements, if not `pip install uvicorn`).

```bash
# Assuming main.py contains the app instance called 'app'
uvicorn main:app --reload
```

## 7. Usage

Once the server is running (typically at `http://127.0.0.1:8000`), you can access the API documentation at:

*   **Swagger UI**: `http://127.0.0.1:8000/docs`

You can test the `/news_query` endpoint directly from the Swagger UI or using tools like Postman/cURL.

```json
POST /news_query
{
  "question": "Which category has the most articles?"
}
```
