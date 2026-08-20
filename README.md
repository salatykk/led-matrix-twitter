# led-matrix-twitter

Display stock quotes, GitHub stars, and crypto prices on an LED matrix (Raspberry Pi). Works in simulation mode without hardware.

## Installation

```bash
pip install -e .

# For Raspberry Pi hardware support:
pip install rgbmatrix
```

## Quick Start

```bash
# Show stock quotes
led-matrix stocks --symbol AAPL

# Show GitHub stars
led-matrix github --repo facebook/react

# Show crypto prices
led-matrix crypto --coin bitcoin

# Scroll custom text
led-matrix scroll --text "Hello World" --color "255,0,0"
```

## Commands

| Command | Description |
|---------|-------------|
| `led-matrix stocks` | Display stock quotes |
| `led-matrix github` | Display GitHub stars |
| `led-matrix crypto` | Display crypto prices |
| `led-matrix scroll` | Scroll text |

## Options

| Flag | Description |
|------|-------------|
| `--symbol, -s` | Stock symbol (default: AAPL) |
| `--repo, -r` | GitHub repo (owner/name) |
| `--coin, -c` | Crypto ID (default: bitcoin) |
| `--interval, -i` | Update interval (seconds) |
| `--color` | RGB color for scroll |

## Environment Variables

```bash
export ALPHA_VANTAGE_API_KEY="your-key"  # For stock data
```

## Hardware Setup (Raspberry Pi)

1. Connect LED matrix panel to GPIO pins
2. Enable SPI: `sudo raspi-config` > Interface > SPI
3. Install rgbmatrix library
4. Run with `sudo` for GPIO access

## Supported Data Sources

- **Stocks**: Alpha Vantage API (free tier available)
- **GitHub**: GitHub API (no key needed)
- **Crypto**: CoinGecko API (free)

## License

MIT
