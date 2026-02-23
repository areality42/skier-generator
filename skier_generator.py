from PIL import Image, ImageDraw
import random
import os

WIDTH, HEIGHT = 1600, 900
OUTPUT_DIR = "generated_skiers"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def random_color():
    return tuple(random.randint(60, 255) for _ in range(3))

def draw_mountain_background(draw):
    draw.rectangle([(0, 0), (WIDTH, HEIGHT)], fill=(120, 170, 240))
    for _ in range(4):
        peak_x = random.randint(-200, WIDTH + 200)
        peak_y = random.randint(int(HEIGHT * 0.05), int(HEIGHT * 0.4))
        base_width = random.randint(500, 900)
        height = random.randint(250, 450)
        points = [
            (peak_x, peak_y),
            (peak_x - base_width // 2, peak_y + height),
            (peak_x + base_width // 2, peak_y + height),
        ]
        draw.polygon(points, fill=(200, 200, 200))
    draw.rectangle([(0, int(HEIGHT * 0.55)), (WIDTH, HEIGHT)], fill=(245, 245, 255))

def draw_skier(draw):
    x = random.randint(int(WIDTH * 0.2), int(WIDTH * 0.8))
    y = random.randint(int(HEIGHT * 0.55), int(HEIGHT * 0.75))
    torso_color = random_color()
    ski_color = random_color()
    pole_color = (80, 80, 80)
    head_color = (240, 210, 170)
    scale = random.uniform(0.7, 1.2)

    body_height = int(160 * scale)
    head_radius = int(20 * scale)
    leg_length = int(70 * scale)

    draw.line(
        [(x, y - body_height // 2), (x, y + body_height // 2)],
        fill=torso_color,
        width=int(10 * scale)
    )
    draw.ellipse(
        [
            (x - head_radius, y - body_height // 2 - head_radius * 2),
            (x + head_radius, y - body_height // 2)
        ],
        fill=head_color
    )

    arm_span = int(90 * scale)
    draw.line([(x, y - 20), (x - arm_span, y + 30)], fill=torso_color, width=int(8 * scale))
    draw.line([(x, y - 20), (x + arm_span, y + 30)], fill=torso_color, width=int(8 * scale))

    pole_offset = int(100 * scale)
    draw.line([(x - arm_span, y + 30), (x - arm_span, y + pole_offset)], fill=pole_color, width=int(4 * scale))
    draw.line([(x + arm_span, y + 30), (x + arm_span, y + pole_offset)], fill=pole_color, width=int(4 * scale))

    draw.line([(x, y + 30), (x - 30, y + 30 + leg_length)], fill=torso_color, width=int(8 * scale))
    draw.line([(x, y + 30), (x + 35, y + 30 + leg_length)], fill=torso_color, width=int(8 * scale))

    ski_y1 = y + 30 + leg_length + 15
    ski_y2 = ski_y1 + int(5 * scale)
    ski_length = int(170 * scale)
    draw.rectangle([(x - 70, ski_y1), (x - 70 + ski_length, ski_y2)], fill=ski_color)
    draw.rectangle([(x - 40, ski_y1 + 15), (x - 40 + ski_length, ski_y2 + 15)], fill=ski_color)

def generate_skiers(num_images=5):
    for i in range(1, num_images + 1):
        img = Image.new("RGB", (WIDTH, HEIGHT))
        draw = ImageDraw.Draw(img)
        draw_mountain_background(draw)
        draw_skier(draw)
        draw_skier(draw)
        out_path = os.path.join(OUTPUT_DIR, f"skier_{i:02d}.jpg")
        img.save(out_path, quality=95)
        print(f"Saved {out_path}")

if __name__ == "__main__":
    generate_skiers(5)
