import os
import math
import random
from io import BytesIO

from PIL import Image, ImageDraw, ImageFont
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, BufferedInputFile
from aiogram import F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import asyncio

# Установите зависимости:
# pip install aiogram pillow

TOKEN = os.getenv("BOT_TOKEN")  # токен от @BotFather
W, H = 600, 700
FRAMES = 24


def get_font(size):
    # DejaVuSans есть в большинстве Linux-систем.
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for path in paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def make_rose_gif():
    random.seed(12)
    font = get_font(13)
    title_font = get_font(30)
    chars = ".*+x♡♥✿"
    cx, cy = W // 2, 365
    radius = 205

    # Маска цветка в форме многолепестковой розы.
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    points = []
    for i in range(1200):
        a = 2 * math.pi * i / 1200
        r = radius * (0.69 + 0.23 * math.cos(6 * a) + 0.06 * math.cos(12 * a))
        points.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    md.polygon(points, fill=255)

    # Внутренние завитки — несколько колец лепестков.
    for k in range(3):
        rr = 118 - k * 28
        pts = []
        for i in range(720):
            a = 2 * math.pi * i / 720
            r = rr * (0.72 + 0.22 * math.cos(5 * a + k * 0.7))
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        md.polygon(pts, fill=255)

    mask_px = mask.load()
    glyphs = []
    for y in range(145, 585, 15):
        for x in range(75, 525, 13):
            if mask_px[x, y] > 0:
                glyphs.append((x, y, random.choice(chars), random.random()))

    frames = []
    for frame_no in range(FRAMES):
        im = Image.new("RGB", (W, H), (5, 4, 10))
        draw = ImageDraw.Draw(im)

        # Заголовок.
        title = "для тебя!"
        box = draw.textbbox((0, 0), title, font=title_font)
        draw.text(((W - (box[2] - box[0])) // 2, 55), title,
                  font=title_font, fill=(255, 190, 220))

        # Мерцающая роза из символов.
        for x, y, ch, phase in glyphs:
            wave = (math.sin(frame_no * 0.45 + phase * 12 + x * 0.03) + 1) / 2
            bright = int(105 + 145 * wave)
            if (x + y + frame_no * 7) % 17 == 0:
                color = (255, 235, 245)
            else:
                color = (bright, max(20, int(bright * 0.12)), max(65, int(bright * 0.48)))
            draw.text((x, y), ch, font=font, fill=color)

        # Небольшие мерцающие частицы вокруг цветка.
        for j in range(85):
            a = j * 2.399 + frame_no * 0.04
            r = 220 + 22 * math.sin(j * 3.1)
            x = int(cx + r * math.cos(a))
            y = int(cy + r * math.sin(a))
            if 0 <= x < W and 0 <= y < H and (j + frame_no) % 3 == 0:
                draw.point((x, y), fill=(255, 150, 205))

        frames.append(im)

    out = BytesIO()
    frames[0].save(out, format="GIF", save_all=True,
                   append_images=frames[1:], duration=90, loop=0,
                   optimize=False)
    return out.getvalue()


bot = Bot(TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start(message: Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌹 Открыть", callback_data="show_rose")]
    ])
    await message.answer(
        "У меня для тебя кое-что особенное 💗\nНажми кнопку или введи /rose",
        reply_markup=keyboard
    )


@dp.callback_query(F.data == "show_rose")
async def show_rose(callback):
    await callback.answer()
    gif = make_rose_gif()
    await callback.message.answer_animation(
        BufferedInputFile(gif, filename="rose.gif"),
        caption="Для тебя ❤️"
    )


@dp.message(Command("rose"))
async def rose(message: Message):
    gif = make_rose_gif()
    await message.answer_animation(
        BufferedInputFile(gif, filename="rose.gif"),
        caption="Для тебя ❤️"
    )


async def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN. Добавьте токен бота в переменные окружения.")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
