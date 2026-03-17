# URL Shortener API

A backend service that converts long URLs into short links.

## Features
- Generate short URLs
- Redirect to original URL
- Store links using SQLite

## Tech Stack
Python
Flask
SQLite

## API Endpoints

POST /shorten
Creates a short URL

GET /<code>
Redirects to original URL