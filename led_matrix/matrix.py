"""LED matrix hardware interface (simulated)."""

import time
from PIL import Image

try:
    from rgbmatrix import RGBMatrix, RGBMatrixOptions
    HAS_HARDWARE = True
except ImportError:
    HAS_HARDWARE = False


class LEDMatrix:
    def __init__(self, width: int = 32, height: int = 8):
        self.width = width
        self.height = height
        self.matrix = None

        if HAS_HARDWARE:
            options = RGBMatrixOptions()
            options.rows = height
            options.cols = width
            options.chain_length = 1
            options.hardware_mapping = "regular"
            self.matrix = RGBMatrix(options=options)
        else:
            print("[LED Matrix] Hardware not found, running in simulation mode")

    def set_image(self, image: Image.Image):
        if self.matrix:
            resized = image.resize((self.width, self.height))
            self.matrix.SetImage(resized.im.id)
        else:
            self._simulate_display(image)

    def _simulate_display(self, image: Image.Image):
        print(f"\n--- LED Matrix ({self.width}x{self.height}) ---")
        for y in range(min(image.height, self.height)):
            row = ""
            for x in range(min(image.width, self.width)):
                r, g, b = image.getpixel((x, y))
                if r + g + b > 100:
                    row += "#"
                elif r + g + b > 0:
                    row += "."
                else:
                    row += " "
            print(f"|{row}|")
        print("-" * (self.width + 2))

    def clear(self):
        if self.matrix:
            self.matrix.Clear()

    def close(self):
        if self.matrix:
            self.matrix.Clear()
