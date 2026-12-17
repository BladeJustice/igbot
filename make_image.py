import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1080  # Instagram square
BG = (20, 24, 38)          # dark navy
TEXT = (255, 255, 255)
ACCENT = (255, 193, 7)     # gold
 
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def make_image(quote, author, out_path="post.jpg"):
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    quote_font = ImageFont.truetype(FONT_BOLD, 64)
    author_font = ImageFont.truetype(FONT_REG, 40)

    # wrap long text into lines of ~24 characters
    wrapped = "\n".join(textwrap.wrap(f"“{quote}”", width=24))

    # measure the text block so we can center it
    box = draw.multiline_textbbox((0, 0), wrapped, font=quote_font, spacing=18)
    text_w, text_h = box[2] - box[0], box[3] - box[1]
    x = (W - text_w) / 2
    y = (H - text_h) / 2 - 40

    draw.multiline_text((x, y), wrapped, font=quote_font, fill=TEXT,
                        spacing=18, align="center")

    # accent line + author
    draw.rectangle([(W/2 - 60, y + text_h + 40), (W/2 + 60, y + text_h + 46)], fill=ACCENT)
    draw.text((W/2, y + text_h + 90), f"— {author}", font=author_font,
              fill=ACCENT, anchor="mm")

    img.save(out_path, quality=95)
    return out_path

if __name__ == "__main__":
    make_image("Discipline is choosing what you want most over what you want now.", "Unknown")
