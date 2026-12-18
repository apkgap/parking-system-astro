from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WIDTH = 1520
HEIGHT = 960

BG = "#FFFFFF"
FILL = "#FFFFFF"
STROKE = "#111827"
TEXT = "#111827"
SUBTEXT = "#4B5563"


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]
        if bold
        else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    )
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    lines: list[tuple[str, ImageFont.FreeTypeFont | ImageFont.ImageFont, str]],
    line_gap: int = 4,
) -> None:
    heights = []
    for text, font, _ in lines:
        bbox = draw.textbbox((0, 0), text, font=font)
        heights.append(bbox[3] - bbox[1])
    total_h = sum(heights) + line_gap * (len(lines) - 1)
    y = cy - total_h // 2
    for idx, (text, font, color) in enumerate(lines):
        bbox = draw.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        draw.text((cx - tw // 2, y), text, font=font, fill=color)
        y += heights[idx] + line_gap


def draw_terminator(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    w: int,
    h: int,
    label: str,
    font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
) -> tuple[int, int, int, int]:
    box = (cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2)
    draw.rounded_rectangle(box, radius=h // 2, fill=FILL, outline=STROKE, width=2)
    draw_centered_text(draw, cx, cy, [(label, font, TEXT)])
    return box


def draw_process(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    w: int,
    h: int,
    title: str,
    subtitle: str,
    f_title: ImageFont.FreeTypeFont | ImageFont.ImageFont,
    f_sub: ImageFont.FreeTypeFont | ImageFont.ImageFont,
) -> tuple[int, int, int, int]:
    box = (cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2)
    draw.rectangle(box, fill=FILL, outline=STROKE, width=2)
    draw_centered_text(draw, cx, cy, [(title, f_title, TEXT), (subtitle, f_sub, SUBTEXT)])
    return box


def draw_decision(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    w: int,
    h: int,
    label: str,
    font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
) -> tuple[int, int, int, int]:
    pts = [(cx, cy - h // 2), (cx + w // 2, cy), (cx, cy + h // 2), (cx - w // 2, cy)]
    draw.polygon(pts, fill=FILL, outline=STROKE)
    draw.line([pts[0], pts[1], pts[2], pts[3], pts[0]], fill=STROKE, width=2)
    draw_centered_text(draw, cx, cy, [(label, font, TEXT)])
    return (cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2)


def draw_connector(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    w: int,
    h: int,
    label: str,
    font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
) -> tuple[int, int, int, int]:
    box = (cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2)
    draw.rounded_rectangle(box, radius=h // 2, fill=FILL, outline=STROKE, width=2)
    draw_centered_text(draw, cx, cy, [(label, font, TEXT)])
    return box


def draw_arrowhead(draw: ImageDraw.ImageDraw, p1: tuple[int, int], p2: tuple[int, int]) -> None:
    x1, y1 = p1
    x2, y2 = p2
    dx = x2 - x1
    dy = y2 - y1
    length = max((dx * dx + dy * dy) ** 0.5, 1.0)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    head_len = 11
    head_w = 5
    tip = (x2, y2)
    left = (x2 - ux * head_len + px * head_w, y2 - uy * head_len + py * head_w)
    right = (x2 - ux * head_len - px * head_w, y2 - uy * head_len - py * head_w)
    draw.polygon([tip, left, right], fill=STROKE)


def draw_polyline_arrow(draw: ImageDraw.ImageDraw, points: list[tuple[int, int]]) -> None:
    for i in range(len(points) - 1):
        draw.line([points[i], points[i + 1]], fill=STROKE, width=2)
    draw_arrowhead(draw, points[-2], points[-1])


def main() -> None:
    img = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(img)

    f_h1 = load_font(28, bold=True)
    f_title = load_font(15, bold=True)
    f_sub = load_font(13, bold=False)
    f_label = load_font(13, bold=False)

    # Centered Title
    title_text = "OK Parking (Astro) - Booking Flowchart"
    bbox = draw.textbbox((0, 0), title_text, font=f_h1)
    draw.text(((WIDTH - (bbox[2] - bbox[0])) // 2, 28), title_text, font=f_h1, fill=TEXT)

    # Column centers
    c1, c2, c3, c4 = 180, 600, 950, 1310
    pw, ph = 240, 62
    dw, dh = 210, 108
    conn_w, conn_h = 132, 42

    # --- Column 1: Entry & Service Selection ---
    s1 = draw_terminator(draw, c1, 120, 170, 52, "Start", f_title)
    p1 = draw_process(draw, c1, 230, pw, ph, "01. Home (/)", "Fetch WPGraphQL okpPageMeta", f_title, f_sub)
    d1 = draw_decision(draw, c1, 385, dw, dh, "Select Service?", f_title)
    p2 = draw_process(draw, c1, 550, pw, ph, "02. /carpark", "Select Location & Dates", f_title, f_sub)
    d2 = draw_decision(draw, c1, 710, dw, dh, "Spaces Available?", f_title)
    conn_a1 = draw_connector(draw, c1, 875, conn_w, conn_h, "Go: Carpark", f_sub)

    draw_polyline_arrow(draw, [(c1, s1[3]), (c1, p1[1])])
    draw_polyline_arrow(draw, [(c1, p1[3]), (c1, d1[1])])
    draw_polyline_arrow(draw, [(c1, d1[3]), (c1, p2[1])])
    draw.text((c1 + 10, d1[3] + 12), "Carpark", font=f_label, fill=TEXT)

    draw_polyline_arrow(draw, [(c1, p2[3]), (c1, d2[1])])
    draw_polyline_arrow(draw, [(c1, d2[3]), (c1, conn_a1[1])])
    draw.text((c1 + 10, d2[3] + 12), "Yes", font=f_label, fill=TEXT)

    # Loop back: Spaces Available? -> No -> 02. /carpark
    loop_x1 = c1 + dw // 2 + 34
    draw_polyline_arrow(draw, [(d2[2], 710), (loop_x1, 710), (loop_x1, 550), (p2[2], 550)])
    draw.text((d2[2] + 8, 718), "No", font=f_label, fill=TEXT)

    # Branch from Select Service? -> Carrent -> Connector Go: Carrent
    conn_b1 = draw_connector(draw, c1 + 195, 385, conn_w, conn_h, "Go: Carrent", f_sub)
    draw_polyline_arrow(draw, [(d1[2], 385), (conn_b1[0], 385)])
    draw.text((d1[2] + 6, 392), "Carrent", font=f_label, fill=TEXT)

    # --- Column 2: Carpark Flow (Go: Carpark -> Go: Checkout) ---
    conn_a2 = draw_connector(draw, c2, 120, conn_w, conn_h, "Go: Carpark", f_sub)
    p3 = draw_process(draw, c2, 260, pw, ph, "03. /carpark/spaces", "Select Parking Slots", f_title, f_sub)
    p4 = draw_process(draw, c2, 410, pw, ph, "04. /carpark/customer", "Driver & Plate Info", f_title, f_sub)
    p5 = draw_process(draw, c2, 560, pw, ph, "05. /carpark/review", "Review Booking Summary", f_title, f_sub)
    conn_c1 = draw_connector(draw, c2, 710, conn_w, conn_h, "Go: Checkout", f_sub)

    draw_polyline_arrow(draw, [(c2, conn_a2[3]), (c2, p3[1])])
    draw_polyline_arrow(draw, [(c2, p3[3]), (c2, p4[1])])
    draw_polyline_arrow(draw, [(c2, p4[3]), (c2, p5[1])])
    draw_polyline_arrow(draw, [(c2, p5[3]), (c2, conn_c1[1])])

    # --- Column 3: Carrent Flow (Go: Carrent -> Go: Checkout) ---
    conn_b2 = draw_connector(draw, c3, 120, conn_w, conn_h, "Go: Carrent", f_sub)
    p6 = draw_process(draw, c3, 250, pw, ph, "06. /carrent", "Search Rental Dates", f_title, f_sub)
    p7 = draw_process(draw, c3, 390, pw, ph, "07. /carrent/results", "Compare Rental Packages", f_title, f_sub)
    d3 = draw_decision(draw, c3, 550, dw, dh, "Package Selected?", f_title)
    p8 = draw_process(draw, c3, 710, pw, ph, "08. /carrent/booking", "Extras & Renter Info", f_title, f_sub)
    conn_c2 = draw_connector(draw, c3, 875, conn_w, conn_h, "Go: Checkout", f_sub)

    draw_polyline_arrow(draw, [(c3, conn_b2[3]), (c3, p6[1])])
    draw_polyline_arrow(draw, [(c3, p6[3]), (c3, p7[1])])
    draw_polyline_arrow(draw, [(c3, p7[3]), (c3, d3[1])])
    draw_polyline_arrow(draw, [(c3, d3[3]), (c3, p8[1])])
    draw.text((c3 + 10, d3[3] + 12), "Yes", font=f_label, fill=TEXT)

    # Loop back: Package Selected? -> No -> 07. /carrent/results
    loop_x3 = c3 + dw // 2 + 34
    draw_polyline_arrow(draw, [(d3[2], 550), (loop_x3, 550), (loop_x3, 390), (p7[2], 390)])
    draw.text((d3[2] + 8, 558), "No", font=f_label, fill=TEXT)
    draw_polyline_arrow(draw, [(c3, p8[3]), (c3, conn_c2[1])])

    # --- Column 4: Checkout & End (Go: Checkout -> End) ---
    conn_c3 = draw_connector(draw, c4, 120, conn_w, conn_h, "Go: Checkout", f_sub)
    p9 = draw_process(draw, c4, 260, pw, ph, "09. /checkout", "Payment & Order Summary", f_title, f_sub)
    d4 = draw_decision(draw, c4, 420, dw, dh, "Payment Valid?", f_title)
    p10 = draw_process(draw, c4, 585, pw, ph, "10. /thank-you", "Booking Confirmed", f_title, f_sub)
    e1 = draw_terminator(draw, c4, 720, 170, 52, "End", f_title)

    draw_polyline_arrow(draw, [(c4, conn_c3[3]), (c4, p9[1])])
    draw_polyline_arrow(draw, [(c4, p9[3]), (c4, d4[1])])
    draw_polyline_arrow(draw, [(c4, d4[3]), (c4, p10[1])])
    draw.text((c4 + 10, d4[3] + 12), "Yes", font=f_label, fill=TEXT)

    # Loop back: Payment Valid? -> No -> 09. /checkout
    loop_x4 = c4 + dw // 2 + 34
    draw_polyline_arrow(draw, [(d4[2], 420), (loop_x4, 420), (loop_x4, 260), (p9[2], 260)])
    draw.text((d4[2] + 8, 428), "No", font=f_label, fill=TEXT)
    draw_polyline_arrow(draw, [(c4, p10[3]), (c4, e1[1])])

    # Auth note box at bottom right (matching clean monochrome style)
    auth_box = draw_process(
        draw,
        c4,
        855,
        340,
        74,
        "Member Auth Flow",
        "/login -> /register -> /forgot-password -> /profile",
        f_title,
        f_sub,
    )
    _ = auth_box

    out_path = Path(__file__).resolve().parent.parent / "docs" / "architecture-flowchart.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")
    print(f"Generated: {out_path}")


if __name__ == "__main__":
    main()
