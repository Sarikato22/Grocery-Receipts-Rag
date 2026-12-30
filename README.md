# GroceryGPT

GroceryGPT is a personal grocery intelligence application built around your Smith’s purchase history. The project will eventually help organize and explore past purchases while preserving the details present in receipts.

## Goals

- Keep useful purchase details, including order dates and numbers, store information, product names and UPCs, quantities, item prices, discounts and coupons, weighted products, tax, and order totals.
- Grow in small, understandable steps, with architectural choices made as the project develops.
- Keep local configuration and personal receipt data out of version control.

Receipt handling and the final transaction model have not been designed yet.

## Intended architecture

The `src/grocery_gpt/` package separates ingestion, processing, retrieval, persistence, and a possible API. SQLite may later store structured transactions, and a vector database may later support semantic retrieval. No provider or database has been selected. See the module READMEs for their intended responsibilities.

## Project layout

```text
.
├── data/
│   ├── raw/receipts/       # Private source receipt PDFs (ignored by Git)
│   ├── processed/          # Future derived data (ignored by Git)
│   └── database/           # Future local database files (ignored by Git)
├── src/grocery_gpt/
│   ├── ingestion/          # Future source import coordination
│   ├── processing/         # Future validation and transformation
│   ├── retrieval/          # Future search and retrieval
│   ├── database/           # Future persistence integration
│   └── api/                # Possible future API
├── tests/                  # Automated tests
├── main.py                 # Minimal runnable entry point
├── pyproject.toml          # Project metadata and Python tooling config
└── requirements.txt        # Basic development dependencies
```

## Setup

Use Python 3.11 or newer. From the project root, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate it with `\.venv\Scripts\Activate.ps1`.

Install the development dependency:

```bash
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` if you want a local configuration file, then edit its values as needed. `.env` is ignored by Git.

## Run

```bash
python main.py
```

The starter prints `GroceryGPT is running.`

## Receipt files

Place receipt PDFs you want to work with later in `data/raw/receipts/`. These files are private local inputs and are excluded from Git. No receipt extraction or processing is currently available.

## Current scope

This repository contains only the starter structure, configuration, and documentation. It does not implement receipt parsing, data processing, a transaction schema, SQLite access, embeddings, vector storage, retrieval, an LLM integration, or an API.
