from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WIDTH = 1600
HEIGHT = 1020

BG = "#F5F7FA"
CARD_BG = "#FFFFFF"
BORDER = "#CBD5E1"
NAVY = "#0F2D52"
BLUE = "#2563EB"
BLUE_SOFT = "#EFF6FF"
BLUE_BORDER = "#93C5FD"
TEAL = "#0D9488"
TEAL_SOFT = "#F0FDFA"
TEAL_BORDER = "#5EEAD4"
SLATE_700 = "#334155"
SLATE_500 = "#64748B"
AMBER = "#D97706"
AMBER_SOFT = "#FFFBEB"
AMBER_BORDER = "#FCD34D"
INDIGO = "#4F46E5"
INDIGO_SOFT = "#EEF2FF"
INDIGO_BORDER = "#A5B4FC"


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        [
            "C:/Windows/Fonts/segoeuib.ttf",
            "C:/Windows/Fonts/arialbd.ttf",
        ]
        if bold
        else [
            "C:/Windows/Fonts/segoeui.ttf",
            "C:/Windows/Fonts/arial.ttf",
        ]
    )
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_round_box(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    fill: str,
    outline: str,
    radius: int = 16,
    width: int = 2,
) -> None:
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    lines: list[tuple[str, ImageFont.FreeTypeFont | ImageFont.ImageFont, str]],
    line_gap: int = 6,
) -> None:
    x1, y1, x2, y2 = box
    cx = (x1 + x2) // 2
    heights = []
    for text, font, _ in lines:
        bbox = draw.textbbox((0, 0), text, font=font)
        heights.append(bbox[3] - bbox[1])
    total_h = sum(heights) + line_gap * (len(lines) - 1)
    y = (y1 + y2 - total_h) // 2
    for idx, (text, font, color) in enumerate(lines):
        bbox = draw.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        draw.text((cx - tw // 2, y), text, font=font, fill=color)
        y += heights[idx] + line_gap


def draw_arrow(
    draw: ImageDraw.ImageDraw,
    start: tuple[int, int],
    end: tuple[int, int],
    color: str = SLATE_500,
    width: int = 3,
    label: str | None = None,
    font: ImageFont.FreeTypeFont | ImageFont.ImageFont | None = None,
) -> None:
    x1, y1 = start
    x2, y2 = end
    draw.line([(x1, y1), (x2, y2)], fill=color, width=width)

    dx = x2 - x1
    dy = y2 - y1
    length = max((dx * dx + dy * dy) ** 0.5, 1.0)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    head_len = 12
    head_w = 6
    tip = (x2, y2)
    left = (x2 - ux * head_len + px * head_w, y2 - uy * head_len + py * head_w)
    right = (x2 - ux * head_len - px * head_w, y2 - uy * head_len - py * head_w)
    draw.polygon([tip, left, right], fill=color)

    if label and font:
        mx, my = (x1 + x2) // 2, (y1 + y2) // 2
        bbox = draw.textbbox((0, 0), label, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        pad_x, pad_y = 8, 4
        draw.rounded_rectangle(
            (mx - tw // 2 - pad_x, my - th // 2 - pad_y - 16, mx + tw // 2 + pad_x, my + th // 2 + pad_y - 16),
            radius=8,
            fill=CARD_BG,
            outline=BORDER,
            width=1,
        )
        draw.text((mx - tw // 2, my - th // 2 - 16), label, font=font, fill=NAVY)


def main() -> None:
    img = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(img)

    f_h1 = load_font(30, bold=True)
    f_h2 = load_font(20, bold=True)
    f_title = load_font(17, bold=True)
    f_body = load_font(14, bold=False)
    f_small = load_font(13, bold=False)
    f_badge = load_font(12, bold=True)

    # Header
    draw.text((60, 34), "OK Parking - Astro Frontend Architecture & Booking Flow", font=f_h1, fill=NAVY)
    draw.text(
        (60, 74),
        "Headless WordPress (WPGraphQL + REST)  ->  Astro 5 + React 19 + Tailwind CSS v4 + shadcn/ui",
        font=f_body,
        fill=SLATE_500,
    )

    # Section 1: System Architecture
    draw_round_box(draw, (60, 114, 1540, 376), fill=CARD_BG, outline=BORDER, radius=20, width=2)
    draw.text((88, 134), "1. System Architecture & Data Layer", font=f_h2, fill=NAVY)

    wp_box = (96, 180, 500, 344)
    draw_round_box(draw, wp_box, fill=AMBER_SOFT, outline=AMBER_BORDER, radius=16, width=2)
    draw_centered_text(
        draw,
        wp_box,
        [
            ("WordPress Backend", f_title, NAVY),
            ("parking-system.local", f_small, AMBER),
            ("mu-plugins/okpark-page-meta.php", f_body, SLATE_700),
            ("mu-plugins/fluffy-graphql.php", f_body, SLATE_700),
            ("WPGraphQL + /wp-json/custom/v1/*", f_small, SLATE_500),
        ],
    )

    astro_box = (640, 180, 1110, 344)
    draw_round_box(draw, astro_box, fill=BLUE_SOFT, outline=BLUE_BORDER, radius=16, width=2)
    draw_centered_text(
        draw,
        astro_box,
        [
            ("Astro 5 Frontend (SSG / Islands)", f_title, NAVY),
            ("src/graphql/catalog.ts + graphql-request", f_body, SLATE_700),
            ("src/lib/wp/api.ts (WP REST Client)", f_body, SLATE_700),
            ("BaseLayout.astro + Shared Shells", f_body, SLATE_700),
            ("Port 4321 -> Static HTML dist/", f_small, BLUE),
        ],
    )

    ui_box = (1170, 180, 1504, 344)
    draw_round_box(draw, ui_box, fill=TEAL_SOFT, outline=TEAL_BORDER, radius=16, width=2)
    draw_centered_text(
        draw,
        ui_box,
        [
            ("UI & Interactive Layer", f_title, NAVY),
            ("Tailwind CSS v4 + Figma Tokens", f_body, SLATE_700),
            ("React 19 + Radix UI + shadcn/ui", f_body, SLATE_700),
            ("Lucide Icons + tw-animate-css", f_body, SLATE_700),
            ("Custom ID + BEM Class per Element", f_small, TEAL),
        ],
    )

    draw_arrow(draw, (500, 262), (640, 262), color=BLUE, width=3, label="GraphQL / REST", font=f_badge)
    draw_arrow(draw, (1110, 262), (1170, 262), color=TEAL, width=3)

    # Section 2: Application Route Flowchart (14 Pages)
    draw_round_box(draw, (60, 404, 1540, 972), fill=CARD_BG, outline=BORDER, radius=20, width=2)
    draw.text((88, 424), "2. Application Route Flowchart (14 Pages)", font=f_h2, fill=NAVY)

    # Home Node
    home_box = (96, 560, 290, 660)
    draw_round_box(draw, home_box, fill=NAVY, outline=NAVY, radius=16, width=2)
    draw_centered_text(
        draw,
        home_box,
        [
            ("01. Home", f_title, "#FFFFFF"),
            ("/", f_body, "#BFDBFE"),
            ("index.astro", f_small, "#93C5FD"),
        ],
    )

    # Carpark Flow (Row 1)
    cp_nodes = [
        ("02. Carpark", "/carpark", "Select Location & Dates"),
        ("03. Spaces", "/carpark/spaces", "Select Parking Slots"),
        ("04. Customer", "/carpark/customer", "Driver & Plate Info"),
        ("05. Review", "/carpark/review", "Confirm Summary"),
    ]
    cp_boxes = []
    start_x = 390
    for i, (title, route, desc) in enumerate(cp_nodes):
        x1 = start_x + i * 230
        box = (x1, 480, x1 + 195, 578)
        cp_boxes.append(box)
        draw_round_box(draw, box, fill=BLUE_SOFT, outline=BLUE_BORDER, radius=14, width=2)
        draw_centered_text(
            draw,
            box,
            [
                (title, f_title, NAVY),
                (route, f_body, BLUE),
                (desc, f_small, SLATE_500),
            ],
        )
        if i > 0:
            prev = cp_boxes[i - 1]
            draw_arrow(draw, (prev[2], 529), (box[0], 529), color=BLUE, width=3)

    # Carrent Flow (Row 2)
    cr_nodes = [
        ("06. Carrent", "/carrent", "Search Rental Dates"),
        ("07. Results", "/carrent/results", "Compare Packages"),
        ("08. Booking", "/carrent/booking", "Extras & Renter Info"),
    ]
    cr_boxes = []
    for i, (title, route, desc) in enumerate(cr_nodes):
        x1 = start_x + i * 230
        box = (x1, 646, x1 + 195, 744)
        cr_boxes.append(box)
        draw_round_box(draw, box, fill=TEAL_SOFT, outline=TEAL_BORDER, radius=14, width=2)
        draw_centered_text(
            draw,
            box,
            [
                (title, f_title, NAVY),
                (route, f_body, TEAL),
                (desc, f_small, SLATE_500),
            ],
        )
        if i > 0:
            prev = cr_boxes[i - 1]
            draw_arrow(draw, (prev[2], 695), (box[0], 695), color=TEAL, width=3)

    # Arrows from Home to Carpark & Carrent
    draw.line([(290, 610), (340, 610)], fill=SLATE_500, width=3)
    draw.line([(340, 529), (340, 695)], fill=SLATE_500, width=3)
    draw_arrow(draw, (340, 529), (390, 529), color=BLUE, width=3)
    draw_arrow(draw, (340, 695), (390, 695), color=TEAL, width=3)

    # Checkout & Thank You
    co_box = (1315, 512, 1504, 608)
    draw_round_box(draw, co_box, fill=AMBER_SOFT, outline=AMBER_BORDER, radius=14, width=2)
    draw_centered_text(
        draw,
        co_box,
        [
            ("09. Checkout", f_title, NAVY),
            ("/checkout", f_body, AMBER),
            ("Payment & Summary", f_small, SLATE_500),
        ],
    )

    ty_box = (1315, 650, 1504, 746)
    draw_round_box(draw, ty_box, fill=AMBER_SOFT, outline=AMBER_BORDER, radius=14, width=2)
    draw_centered_text(
        draw,
        ty_box,
        [
            ("10. Thank You", f_title, NAVY),
            ("/thank-you", f_body, AMBER),
            ("Booking Confirmed", f_small, SLATE_500),
        ],
    )

    draw_arrow(draw, (cp_boxes[-1][2], 529), (co_box[0], 550), color=BLUE, width=3)
    draw.line([(cr_boxes[-1][2], 695), (1292, 695), (1292, 575)], fill=TEAL, width=3)
    draw_arrow(draw, (1292, 575), (co_box[0], 575), color=TEAL, width=3)
    draw_arrow(draw, (1410, 608), (1410, 650), color=AMBER, width=3)

    # Auth & Member Row (Row 3)
    auth_nodes = [
        ("11. Login", "/login", "Member Sign-in"),
        ("12. Register", "/register", "Create Account"),
        ("13. Forgot Password", "/forgot-password", "Reset Credentials"),
        ("14. Profile", "/profile", "Bookings & Vehicles"),
    ]
    auth_boxes = []
    for i, (title, route, desc) in enumerate(auth_nodes):
        x1 = 390 + i * 280
        box = (x1, 824, x1 + 235, 922)
        auth_boxes.append(box)
        draw_round_box(draw, box, fill=INDIGO_SOFT, outline=INDIGO_BORDER, radius=14, width=2)
        draw_centered_text(
            draw,
            box,
            [
                (title, f_title, NAVY),
                (route, f_body, INDIGO),
                (desc, f_small, SLATE_500),
            ],
        )

    draw.line([(193, 660), (193, 873)], fill=INDIGO, width=2)
    draw_arrow(draw, (193, 873), (390, 873), color=INDIGO, width=2, label="Auth", font=f_badge)
    draw_arrow(draw, (auth_boxes[0][2], 873), (auth_boxes[1][0], 873), color=INDIGO, width=2)
    draw_arrow(draw, (auth_boxes[1][2], 873), (auth_boxes[2][0], 873), color=INDIGO, width=2)
    draw_arrow(draw, (auth_boxes[2][2], 873), (auth_boxes[3][0], 873), color=INDIGO, width=2)

    out_path = Path(__file__).resolve().parent.parent / "docs" / "architecture-flowchart.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")
    print(f"Generated: {out_path}")


if __name__ == "__main__":
    main()
