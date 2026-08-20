"""CLI entry point for led-matrix-twitter."""

import time
import signal
import sys

import click
from rich.console import Console

from .data_sources import get_stock_quote, get_github_stars, get_crypto_price
from .renderer import LEDRenderer
from .matrix import LEDMatrix

console = Console()
running = True


def signal_handler(sig, frame):
    global running
    running = False


signal.signal(signal.SIGINT, signal_handler)


@click.group()
@click.version_option(version="0.1.0")
def main():
    """led-matrix-twitter: LED matrix display for stocks and GitHub stars."""
    pass


@main.command()
@click.option("--symbol", "-s", default="AAPL", help="Stock symbol")
@click.option("--interval", "-i", default=60, help="Update interval (seconds)")
@click.option("--api-key", envvar="ALPHA_VANTAGE_API_KEY", default="")
def stocks(symbol: str, interval: int, api_key: str):
    """Display stock quotes on LED matrix."""
    matrix = LEDMatrix()
    renderer = LEDRenderer()

    console.print(f"Displaying {symbol} every {interval}s (Ctrl+C to stop)")

    while running:
        data = get_stock_quote(symbol, api_key)
        image = renderer.draw_stock(data["symbol"], data["price"], data["change"])
        matrix.set_image(image)

        console.print(f"{data['symbol']}: ${data['price']:.2f} ({data['change']:+.2f})")
        time.sleep(interval)

    matrix.close()
    console.print("\nStopped")


@main.command()
@click.option("--repo", "-r", required=True, help="GitHub repo (owner/name)")
@click.option("--interval", "-i", default=300, help="Update interval (seconds)")
def github(repo: str, interval: int):
    """Display GitHub stars on LED matrix."""
    parts = repo.split("/")
    if len(parts) != 2:
        console.print("[red]Invalid repo format. Use: owner/name[/red]")
        return

    matrix = LEDMatrix()
    renderer = LEDRenderer()

    console.print(f"Displaying {repo} every {interval}s (Ctrl+C to stop)")

    while running:
        data = get_github_stars(parts[0], parts[1])
        image = renderer.draw_stars(data["repo"], data["stars"])
        matrix.set_image(image)

        console.print(f"{data['repo']}: {data['stars']} stars")
        time.sleep(interval)

    matrix.close()
    console.print("\nStopped")


@main.command()
@click.option("--coin", "-c", default="bitcoin", help="Cryptocurrency ID")
@click.option("--interval", "-i", default=60, help="Update interval (seconds)")
def crypto(coin: str, interval: int):
    """Display crypto prices on LED matrix."""
    matrix = LEDMatrix()
    renderer = LEDRenderer()

    console.print(f"Displaying {coin} every {interval}s (Ctrl+C to stop)")

    while running:
        data = get_crypto_price(coin)
        image = renderer.draw_crypto(data["coin"], data["price"], data["change_24h"])
        matrix.set_image(image)

        console.print(f"{data['coin']}: ${data['price']:,.2f} ({data['change_24h']:+.1f}%)")
        time.sleep(interval)

    matrix.close()
    console.print("\nStopped")


@main.command()
@click.option("--text", "-t", required=True, help="Text to scroll")
@click.option("--color", default="255,255,255", help="RGB color (R,G,B)")
def scroll(text: str, color: str):
    """Scroll text on LED matrix."""
    matrix = LEDMatrix()
    renderer = LEDRenderer()

    try:
        r, g, b = [int(x) for x in color.split(",")]
        rgb = (r, g, b)
    except ValueError:
        rgb = (255, 255, 255)

    console.print(f"Scrolling: {text}")

    frames = renderer.scroll_text(text, rgb)
    for frame in frames:
        matrix.set_image(frame)
        time.sleep(0.05)

    matrix.close()


if __name__ == "__main__":
    main()
