# URL Shortener API

A backend REST API that converts long URLs into short links and redirects users to the original URL.

## Features
- Generate unique short URLs
- Redirect short URLs to original links
- Store URL mappings using SQLite
- REST API built with Flask

## Tech Stack
Python  
Flask  
SQLite

## API Endpoints

POST /shorten  
Creates a short URL

Request Example:
{
"url": "https://google.com"
}

Response Example:
{
"short_url": "http://localhost:5000/abc12"
}

GET /<code>  
Redirects to the original URL

## How to Run

1. Clone the repository
2. Install dependencies

pip install -r requirements.txt

3. Run the server

python app.py
