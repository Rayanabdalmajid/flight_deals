# Flight Deals Finder

## How it works
Reads a list of cities and their average flight prices from a Google Sheet using the Sheety API.
Searches Google Flights for those cities using serp API.
When it finds a good deal, sends you an email with the flight details.

## Update 
create a google form where you ask users for their first and last names along with their email address,
and link it on a new page under "users" in the same google sheet we used above.
if the program found a good deal now it fetches customer's emails from the spread sheet and sends the flight details.

## Setup
Create a .env file in the project folder with these variables:
SERP_API_KEY
SHEETY_USERNAME
SHEETY_PASSWORD
SHEETY_PRICES_ENDPOINT
SHEETY_USERS_ENDPOINT
SENDER_EMAIL
SENDER_PASSWORD

Install the required packages with pip:
requests
requests-cache
python-dotenv

uncomment (requests_cache.install_cache) before running the program
Run main.py.

## Notes
The program uses Basic Authentication for the Sheety API.
Email is set up for Gmail's SMTP server. If you use another provider, change the SMTP settings.
For Gmail, SENDER_PASSWORD should be an App Password, not your normal account password.
