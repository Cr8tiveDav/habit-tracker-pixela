# Habit Tracker (Pixela API)

A simple Python script for tracking daily habits (e.g., cycling distance in `km`) using the [Pixela API](https://pixe.la/) via HTTP `POST`, `PUT`, and `DELETE` requests.

## Prerequisites

- Python 3.12+ *(uses nested double quotes inside f-strings)*
- A [Pixela](https://pixe.la/) account token

## Setup

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install requests python-dotenv
   ```

3. Create a `.env` file in the project root:
   ```env
   TOKEN=your_pixela_secret_token
   ```

## Usage

Run the script:

```bash
python main.py
```

### Operations in `main.py`

Uncomment the request block you want to run:

| Operation | Method | Endpoint |
| :--- | :--- | :--- |
| Create user | `POST` | `https://pixe.la/v1/users` |
| Create habit graph (`graph1`) | `POST` | `https://pixe.la/v1/users/{USERNAME}/graphs` |
| Log today's pixel | `POST` | `https://pixe.la/v1/users/{USERNAME}/graphs/graph1` |
| Update today's pixel | `PUT` | `https://pixe.la/v1/users/{USERNAME}/graphs/graph1/{YYYYMMDD}` |
| Delete today's pixel | `DELETE` | `https://pixe.la/v1/users/{USERNAME}/graphs/graph1/{YYYYMMDD}` |
