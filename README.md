# Habit Tracker CLI (Pixela API)

A Python CLI tool for tracking daily habits (e.g., cycling distance in `km`) using the [Pixela API](https://pixe.la/) via HTTP `POST`, `PUT`, and `DELETE` requests.

## Prerequisites

- Python 3.10+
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
   *(Optional: set `PIXELA_USERNAME` in `.env` to override the default username `cr8tivedav`.)*

---

## Step-by-Step CLI Usage

Run `python main.py --help` (or `python main.py <command> --help`) at any time to see available flags.

### Step 1: Create a Pixela User *(one-time)*

```bash
python main.py init-user
```

### Step 2: Create & Configure a Habit Graph *(one-time per habit)*

```bash
# Uses defaults: --id graph1 --name cycling --unit km --type float --color shibafu
python main.py init-graph

# Or customize your habit graph:
python main.py init-graph --id reading --name "Reading" --unit pages --type int --color sora
```

Available `--color` themes: `shibafu` (green), `momiji` (red), `sora` (blue), `ichou` (yellow), `ajisai` (purple), `kuro` (black).

View your live graph in the browser at:
```text
https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}.html
```

### Step 3: Log a Daily Pixel

```bash
# Log for today
python main.py log 25

# Log for a specific date or graph
python main.py log 15.5 --date 20261224 --graph graph1
```

### Step 4: Update an Existing Pixel

```bash
python main.py update 50
python main.py update 40 --date 20261224 --graph graph1
```

### Step 5: Delete a Pixel

```bash
python main.py delete
python main.py delete --date 20261224 --graph graph1
```

---

## Quick Endpoint Reference

| Step | CLI Command | Method | Endpoint |
| :--- | :--- | :--- | :--- |
| 1 | `init-user` | `POST` | `https://pixe.la/v1/users` |
| 2 | `init-graph` | `POST` | `https://pixe.la/v1/users/{USERNAME}/graphs` |
| 3 | `log <qty>` | `POST` | `https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}` |
| 4 | `update <qty>` | `PUT` | `https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}/{YYYYMMDD}` |
| 5 | `delete` | `DELETE` | `https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}/{YYYYMMDD}` |
