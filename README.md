# Habit Tracker (Pixela API)

A Python script for tracking daily habits (e.g., cycling distance in `km`) using the [Pixela API](https://pixe.la/) via HTTP `POST`, `PUT`, and `DELETE` requests.

## Prerequisites

- Python 3.12+ *(uses nested double quotes inside f-strings)*
- `requests` and `python-dotenv`

## Setup

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and set your chosen Pixela secret token (8–128 characters):
   ```bash
   cp .env.example .env
   ```
   ```env
   TOKEN=your_pixela_secret_token
   ```

4. Set your `USERNAME` in `main.py` (lowercase alphanumeric, e.g. `cr8tivedav`).

---

## Step-by-Step Implementation Guide

Pixela operations must be run in order the first time you set up a habit. In `main.py`, uncomment **one step at a time**, run `python main.py`, confirm the JSON response says `"isSuccess": true`, and comment it back out before moving on.

### Step 1: Create a Pixela User *(one-time)*

- **Endpoint:** `POST https://pixe.la/v1/users`
- **Payload:** `token`, `username`, `agreeTermsOfService: "yes"`, `notMinor: "yes"`
- Uncomment `create_user = requests.post(...)` in `main.py` and run `python main.py`.
- Once your user is created, comment it back out so you don't recreate it on subsequent runs.

### Step 2: Create & Configure a Habit Graph *(one-time per habit)*

- **Endpoint:** `POST https://pixe.la/v1/users/{USERNAME}/graphs`
- **Auth Header:** `X-USER-TOKEN: <TOKEN>` *(required for this step and all steps below)*
- **Payload (`graph_config`):**
  - `id`: Graph ID (e.g., `graph1`)
  - `name`: Habit name (e.g., `cycling`)
  - `unit`: Measurement unit (e.g., `km`, `pages`, `minutes`)
  - `type`: `int` or `float`
  - `color`: `shibafu` (green), `momiji` (red), `sora` (blue), `ichou` (yellow), `ajisai` (purple), or `kuro` (black)
- Uncomment `graph_response = requests.post(...)` and run `python main.py`.
- View your live habit graph in the browser at:
  ```text
  https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}.html
  ```
- Comment `graph_response` back out once created.

### Step 3: Post (Log) a Daily Pixel

- **Endpoint:** `POST https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}`
- **Payload (`pixel_config`):**
  - `date`: Formatted as `YYYYMMDD` using `datetime.now().strftime("%Y%m%d")`
  - `quantity`: Value as a **string** (e.g., `"25"`)
- Uncomment `pixel_response = requests.post(...)` and run `python main.py` to log today's progress.

### Step 4: Update an Existing Pixel

- **Endpoint:** `PUT https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}/{YYYYMMDD}`
- **Payload (`update_data`):** `{ "quantity": "50" }` *(must be a string)*
- Uncomment `update_response = requests.put(...)` and run `python main.py` to overwrite that day's entry.

### Step 5: Delete a Pixel

- **Endpoint:** `DELETE https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}/{YYYYMMDD}`
- **Auth Header:** `X-USER-TOKEN: <TOKEN>`
- Run `delete_response = requests.delete(...)` to remove that day's pixel from the graph.

---

## Quick Endpoint Reference

| Step | Operation | Method | Endpoint |
| :--- | :--- | :--- | :--- |
| 1 | Create user | `POST` | `https://pixe.la/v1/users` |
| 2 | Create graph | `POST` | `https://pixe.la/v1/users/{USERNAME}/graphs` |
| 3 | Log a pixel | `POST` | `https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}` |
| 4 | Update a pixel | `PUT` | `https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}/{YYYYMMDD}` |
| 5 | Delete a pixel | `DELETE` | `https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}/{YYYYMMDD}` |
