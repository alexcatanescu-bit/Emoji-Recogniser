# Load OpenCV, NumPy (grids of numbers) and Pillow (images and text)
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Load the Mac's emoji font at size 160
font = ImageFont.truetype("/System/Library/Fonts/Apple Color Emoji.ttc", 160)

# Take a photo and an emoji, and return the photo with the emoji on it
def draw_emoji(frame, emoji):
    # No gesture found, so return the photo unchanged
    if emoji == "":
        return frame

    # Convert the photo from OpenCV's format to Pillow's
    picture = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

    # Draw the emoji near the top left. [0] drops a hidden extra
    # character that some emoji have
    ImageDraw.Draw(picture).text((30, 30), emoji[0], font=font, embedded_color=True)

    # Convert back to OpenCV's format and return it
    return cv2.cvtColor(np.array(picture), cv2.COLOR_RGB2BGR)