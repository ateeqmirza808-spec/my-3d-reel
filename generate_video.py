import sys
import math
import subprocess
from PIL import Image, ImageDraw

def draw_3d_shaded_oval(base_img, cx, cy, rx, ry, base_color, highlight=(255, 240, 225)):
    layer = Image.new("RGBA", base_img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    steps = 22
    for i in range(steps):
        ratio = i / steps
        crx = int(rx * (1 - ratio * 0.72))
        cry = int(ry * (1 - ratio * 0.72))
        ox = int(-rx * 0.22 * ratio)
        oy = int(-ry * 0.22 * ratio)
        r = int(base_color[0] + (highlight[0] - base_color[0]) * (ratio ** 1.5))
        g = int(base_color[1] + (highlight[1] - base_color[1]) * (ratio ** 1.5))
        b = int(base_color[2] + (highlight[2] - base_color[2]) * (ratio ** 1.5))
        d.ellipse([cx - crx + ox, cy - cry + oy, cx + crx + ox, cy + cry + oy], fill=(r, g, b, 255))
    base_img.alpha_composite(layer)

def create_muqeet_style_reel(topic="Ammi Ka Gussa", output_file="3d_viral_reel.mp4", duration_sec=15):
    fps = 24
    width, height = 540, 960
    total_frames = fps * duration_sec
    frames = []

    for f in range(total_frames):
        t = f / fps
        img = Image.new("RGBA", (width, height), (235, 215, 185, 255))
        draw = ImageDraw.Draw(img)

        # Pakistani Home Room Background (Wall, Wooden Door & Tile Floor)
        draw.rectangle([0, 0, width, 680], fill=(242, 222, 192, 255))
        # Wooden Door on Left
        draw.rectangle([35, 190, 215, 680], fill=(125, 72, 38, 255), outline=(85, 45, 20, 255), width=6)
        draw.rectangle([55, 220, 195, 420], outline=(95, 52, 24, 255), width=4)
        draw.ellipse([180, 445, 196, 461], fill=(230, 190, 60, 255))
        # Room Floor
        draw.rectangle([0, 680, width, height], fill=(185, 155, 125, 255))
        draw.line([(0, 680), (width, 680)], fill=(120, 95, 75, 255), width=4)

        mom_angry = (int(t) % 4) in [0, 1]
        shake_x = int(math.sin(t * 28) * 5) if mom_angry else 0
        bob_y = int(math.sin(t * 4) * 5)

        # --- CHARACTER 1: ANGRY DESI AMMI (YELLOW SUIT + PINK DUPATTA) ---
        mx, my = 185 + shake_x, 440 + bob_y

        # Pink Dupatta / Scarf behind head & shoulders
        draw.rounded_rectangle([mx - 95, my - 88, mx + 95, my + 240], radius=55, fill=(235, 85, 145, 255), outline=(180, 45, 100, 255), width=4)
        # Yellow Kameez (Outfit)
        draw.rounded_rectangle([mx - 78, my + 95, mx + 78, my + 275], radius=38, fill=(245, 195, 35, 255), outline=(200, 145, 15, 255), width=3)
        # Hands on Hips (Classic Desi Mom Pose)
        draw.line([(mx - 75, my + 125), (mx - 115, my + 185), (mx - 72, my + 225)], fill=(225, 175, 130, 255), width=16)
        draw.line([(mx + 75, my + 125), (mx + 115, my + 185), (mx + 72, my + 225)], fill=(225, 175, 130, 255), width=16)

        # Neck & 3D Face
        draw.rectangle([mx - 20, my + 68, mx + 20, my + 105], fill=(220, 170, 125, 255))
        draw_3d_shaded_oval(img, mx, my, 74, 84, (232, 182, 138))
        draw = ImageDraw.Draw(img)

        # Hair & Pink Dupatta Border on Head
        draw.pieslice([mx - 74, my - 84, mx + 74, my + 10], start=180, end=360, fill=(25, 20, 20, 255))
        draw.arc([mx - 82, my - 90, mx + 82, my + 95], start=170, end=370, fill=(245, 95, 155, 255), width=12)

        # Wide Shocked/Angry Cartoon Eyes (Muqeet Animation Style)
        eye_r = 21 if mom_angry else 17
        draw.ellipse([mx - 44, my - 24, mx - 44 + eye_r*2, my - 24 + eye_r*2], fill=(255, 255, 255, 255), outline=(20, 20, 20, 255), width=3)
        draw.ellipse([mx + 6, my - 24, mx + 6 + eye_r*2, my - 24 + eye_r*2], fill=(255, 255, 255, 255), outline=(20, 20, 20, 255), width=3)
        # Pupils
        draw.ellipse([mx - 28, my - 10, mx - 16, my + 2], fill=(15, 15, 20, 255))
        draw.ellipse([mx + 22, my - 10, mx + 34, my + 2], fill=(15, 15, 20, 255))
        # Sharp Angry Eyebrows
        draw.line([(mx - 46, my - 34), (mx - 10, my - 22)], fill=(20, 15, 15, 255), width=6)
        draw.line([(mx + 10, my - 22), (mx + 46, my - 34)], fill=(20, 15, 15, 255), width=6)

        # Expressive Shouting Mouth
        mm_h = int(12 + abs(math.sin(t * 22)) * 22) if mom_angry else 8
        draw.ellipse([mx - 22, my + 28, mx + 22, my + 28 + mm_h], fill=(145, 20, 35, 255), outline=(40, 10, 15, 255), width=3)

        # --- CHARACTER 2: SCARED DESI KID (RIGHT) ---
        kbob = int(math.cos(t * 5) * 4)
        kx, ky = 395, 515 + kbob
        kid_talking = not mom_angry

        draw.rounded_rectangle([kx - 65, ky + 75, kx + 65, ky + 225], radius=30, fill=(45, 135, 220, 255))
        draw.rectangle([kx - 16, ky + 55, kx + 16, ky + 85], fill=(235, 185, 140, 255))
        draw_3d_shaded_oval(img, kx, ky, 60, 68, (238, 190, 145))
        draw = ImageDraw.Draw(img)
        draw.pieslice([kx - 62, ky - 72, kx + 62, ky + 5], start=180, end=360, fill=(25, 22, 20, 255))

        # Big Nervous Eyes
        draw.ellipse([kx - 34, ky - 16, kx - 6, ky + 12], fill=(255, 255, 255, 255), outline=(20, 20, 20, 255), width=2)
        draw.ellipse([kx + 6, ky - 16, kx + 34, ky + 12], fill=(255, 255, 255, 255), outline=(20, 20, 20, 255), width=2)
        draw.ellipse([kx - 24, ky - 6, kx - 14, ky + 4], fill=(15, 15, 20, 255))
        draw.ellipse([kx + 16, ky - 6, kx + 26, ky + 4], fill=(15, 15, 20, 255))

        km_h = int(6 + abs(math.sin(t * 18)) * 14) if kid_talking else 6
        draw.ellipse([kx - 16, ky + 26, kx + 16, ky + 26 + km_h], fill=(150, 35, 45, 255))

        # Top Meme Caption Banner (TikTok Style)
        draw.rectangle([0, 0, width, 155], fill=(255, 255, 255, 245))
        draw.text((35, 55), topic[:38], fill=(15, 15, 20, 255))

        frames.append(img.convert("RGB"))

    temp_gif = "temp_reel.gif"
    frames[0].save(temp_gif, save_all=True, append_images=frames[1:], duration=int(1000/fps), loop=0)
    subprocess.run(["ffmpeg", "-y", "-i", temp_gif, "-movflags", "faststart", "-pix_fmt", "yuv420p", output_file], check=True)
    print(f"Muqeet-style 3D Reel generated: {output_file}")

if __name__ == "__main__":
    topic_arg = sys.argv[1] if len(sys.argv) > 1 else "When you start coughing in front of your Desi Mom"
    sec_arg = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    create_muqeet_style_reel(topic_arg, "3d_viral_reel.mp4", sec_arg)
