# Binance Futures Testnet Trading Bot

This project is a simple Python CLI trading bot that places orders on Binance Futures Testnet.

## Features

- Market Orders
- Limit Orders
- BUY and SELL support
- CLI input using argparse
- Logging of API requests and responses
- Error handling and input validation

## Setup

Install dependencies:

pip install -r requirements.txt

Add your Binance Testnet API keys in:

bot/client.py

## Example Usage

Market Order:

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

Limit Order:

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 75000