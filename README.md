# Binance Futures Testnet Trading Bot

## Overview
This project is a simple Python CLI application that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

The application demonstrates:
- Clean project structure
- CLI input validation
- Logging of API requests and responses
- Error handling

## Project Structure

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading_bot.log
│
├── cli.py
├── requirements.txt
└── README.md

## Setup

1. Clone the repository

2. Create virtual environment

python -m venv venv

3. Activate environment

Windows:
venv\Scripts\activate

4. Install dependencies

pip install -r requirements.txt

5. Set Binance API keys

PowerShell:

$env:BINANCE_API_KEY="your_api_key"
$env:BINANCE_API_SECRET="your_api_secret"

## Example Usage

MARKET Order:

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

LIMIT Order:

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000

## Logs

All API requests, responses, and errors are logged in:

logs/trading_bot.log