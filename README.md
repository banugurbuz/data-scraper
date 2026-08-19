# Book Data Scraper

A beginner-friendly Python web scraping project built to learn the fundamentals of web scraping, HTML parsing, pagination, structured data, and Git.
The scraper collects book information from [Books to Scrape](https://books.toscrape.com/), a website designed for practicing web scraping.

## Features

* Sends HTTP requests using `requests`
* Parses HTML using `BeautifulSoup`
* Extracts book titles
* Extracts prices
* Extracts availability information
* Extracts star ratings
* Automatically follows pagination
* Scrapes all 1,000 books across 50 pages
* Stores each book as structured Python data
* Exports the collected data to a CSV file

## Tools and Libraries

* Python 3
* `requests`
* `BeautifulSoup4`
* Git

## Installation

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

Run the scraper:

```bash
python main.py
```

After the scraper finishes, it creates a file named:

`books.csv`

The CSV file contains the following fields:

* `title`
* `price`
* `availability`
* `rating`

## Project Structure

```text
data-scraper/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

The generated `books.csv` file and the local `venv/` directory are excluded from Git.

## Purpose

This project was created as a learning exercise to understand how a web scraper works step by step, including HTTP requests, HTML inspection, CSS selectors, pagination, structured data, CSV export, and version control with Git.
