"""Text rendering for LED matrix display."""

from PIL import Image, ImageDraw, ImageFont


class LEDRenderer:
    def __init__(self, width: int = 32, height: int = 8):
        self.width = width
        self.height = height
        self.image = Image.new("RGB", (width, height), (0, 0, 0))
        self.draw = ImageDraw.Draw(self.image)
        try:
            self.font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 8)
        except (OSError, IOError):
            self.font = ImageFont.load_default()

    def clear(self):
        self.image = Image.new("RGB", (self.width, self.height), (0, 0, 0))
        self.draw = ImageDraw.Draw(self.image)

    def draw_text(self, text: str, x: int, y: int, color: tuple = (255, 255, 255)):
        self.draw.text((x, y), text, font=self.font, fill=color)

    def draw_stock(self, symbol: str, price: float, change: float):
        self.clear()

        color = (0, 255, 0) if change >= 0 else (255, 0, 0)
        arrow = "+" if change >= 0 else ""

        self.draw_text(f"{symbol}", 0, 0, (255, 255, 0))
        self.draw_text(f"${price:.2f}", 0, 10, (255, 255, 255))
        self.draw_text(f"{arrow}{change:.2f}", 0, 18, color)

        return self.image

    def draw_stars(self, repo: str, stars: int):
        self.clear()

        self.draw_text(repo[:16], 0, 0, (255, 255, 0))
        self.draw_text(f"Stars: {stars}", 0, 10, (255, 215, 0))

        return self.image

    def draw_crypto(self, coin: str, price: float, change: float):
        self.clear()

        color = (0, 255, 0) if change >= 0 else (255, 0, 0)
        arrow = "+" if change >= 0 else ""

        self.draw_text(coin.upper()[:16], 0, 0, (255, 165, 0))
        self.draw_text(f"${price:,.2f}", 0, 10, (255, 255, 255))
        self.draw_text(f"{arrow}{change:.1f}%", 0, 18, color)

        return self.image

    def scroll_text(self, text: str, color: tuple = (255, 255, 255)):
        self.clear()
        bbox = self.font.getbbox(text)
        text_width = bbox[2] - bbox[0]

        frames = []
        for offset in range(self.width + text_width):
            frame = self.image.copy()
            draw = ImageDraw.Draw(frame)
            draw.text((self.width - offset, 2), text, font=self.font, fill=color)
            frames.append(frame.copy())

        return frames
