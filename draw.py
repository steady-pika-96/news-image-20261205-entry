from PIL import Image, ImageDraw, ImageFont
import os
import math

def wrap_text(draw, text, font, max_width):
    words = text.split()
    lines = []
    current_line = []
    current_width = 0
    
    for word in words:
        word_width = draw.textlength(word, font=font)
        space_width = draw.textlength(" ", font=font)
        
        if current_line:
            test_width = current_width + space_width + word_width
        else:
            test_width = word_width
        
        if test_width <= max_width:
            if current_line:
                current_line.append(" ")
            current_line.append(word)
            current_width = test_width
        else:
            if current_line:
                lines.append(("".join(current_line), current_width))
            current_line = [word]
            current_width = word_width
    
    if current_line:
        lines.append(("".join(current_line), current_width))
    
    return lines

def draw_image():
    SIZE = 1024
    MARGIN = 30
    TITLE_HEIGHT = 100
    PANEL_WIDTH = (SIZE - 2 * MARGIN) // 2
    PANEL_HEIGHT = (SIZE - TITLE_HEIGHT - 2 * MARGIN) // 3
    
    PANEL_INNER_WIDTH = PANEL_WIDTH
    
    img = Image.new('RGB', (SIZE, SIZE), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    title_font_size = 48
    title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", title_font_size)
    region_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
    headline_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    caption_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 19)
    stat_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 46)
    
    draw.rectangle([0, 0, SIZE, TITLE_HEIGHT], fill=(20, 20, 50))
    
    title_text = "THE WORLD ON SATURDAY 5 DECEMBER 2026"
    title_available_width = SIZE - 80
    
    title_font_size = 48
    while title_font_size > 10:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", title_font_size)
        title_width = draw.textlength(title_text, font=title_font)
        if title_width < title_available_width:
            break
        title_font_size -= 2
    
    title_x = SIZE // 2 - title_width // 2
    draw.text((title_x, 25), title_text, font=title_font, fill=(255, 255, 255))
    assert title_width < title_available_width, f"Title overflow: {title_width} >= {title_available_width}"
    
    panels = [
        {
            "region": "UKRAINE",
            "headline": "Drones Hit Kyiv and Dam",
            "caption": "12 killed, 123 drones, 25 missiles launched",
            "stat": "12",
            "x": MARGIN, "y": TITLE_HEIGHT + MARGIN,
            "icon": "missile"
        },
        {
            "region": "CHINA",
            "headline": "Tunnel Fire Kills 26",
            "caption": "Trapped passengers die in Fujian highway tunnel blaze",
            "stat": "26",
            "x": MARGIN + PANEL_WIDTH, "y": TITLE_HEIGHT + MARGIN,
            "icon": "fire"
        },
        {
            "region": "USA",
            "headline": "Fort Hood Shooter Executed",
            "caption": "First US military firing squad since 1961",
            "stat": "1961",
            "x": MARGIN, "y": TITLE_HEIGHT + MARGIN + PANEL_HEIGHT,
            "icon": "star"
        },
        {
            "region": "HORMUZ",
            "headline": "F-16 Crashes, Pilot Rescued",
            "caption": "Iran sea drone destroyed near Strait of Hormuz",
            "stat": "F-16",
            "x": MARGIN + PANEL_WIDTH, "y": TITLE_HEIGHT + MARGIN + PANEL_HEIGHT,
            "icon": "jet"
        },
        {
            "region": "AFRICA",
            "headline": "Ebola Tops 12,500 Cases",
            "caption": "6,166 dead in multi-country outbreak",
            "stat": "12,500",
            "x": MARGIN, "y": TITLE_HEIGHT + MARGIN + 2 * PANEL_HEIGHT,
            "icon": "virus"
        },
        {
            "region": "PAKISTAN",
            "headline": "Mine Siege Ends, 8 Dead",
            "caption": "Reko Diq copper-gold mine attack, 7 gunmen killed",
            "stat": "8",
            "x": MARGIN + PANEL_WIDTH, "y": TITLE_HEIGHT + MARGIN + 2 * PANEL_HEIGHT,
            "icon": "mountain"
        }
    ]
    
    max_text_width = 0
    
    for panel in panels:
        px, py = panel["x"], panel["y"]
        draw.rectangle([px, py, px + PANEL_WIDTH, py + PANEL_HEIGHT], fill=(248, 248, 250), outline=(180, 180, 190))
        
        region_tag_y = py + 8
        draw.text((px + PANEL_WIDTH // 2, region_tag_y), panel["region"], font=region_font, fill=(80, 80, 100), anchor="mt")
        
        headline_lines = wrap_text(draw, panel["headline"], headline_font, PANEL_INNER_WIDTH)
        assert len(headline_lines) == 1, f"Headline must fit one line for {panel['region']}: {len(headline_lines)} lines"
        headline_y_start = py + 36
        headline_width = headline_lines[0][1]
        print(f"{panel['region']} stat={panel['stat']}")
        assert headline_width < PANEL_INNER_WIDTH, f"Headline overflow: {headline_width} >= {PANEL_INNER_WIDTH}"
        max_text_width = max(max_text_width, headline_width)
        draw.text((px + PANEL_WIDTH // 2, headline_y_start), headline_lines[0][0], font=headline_font, fill=(30, 30, 60), anchor="mt")
        
        caption_lines = wrap_text(draw, panel["caption"], caption_font, PANEL_INNER_WIDTH)
        caption_y_start = py + 80
        for i, (line_text, line_width) in enumerate(caption_lines):
            assert line_width < PANEL_INNER_WIDTH, f"Caption overflow: {line_width} >= {PANEL_INNER_WIDTH}"
            max_text_width = max(max_text_width, line_width)
            line_y = caption_y_start + i * 24
            draw.text((px + PANEL_WIDTH // 2, line_y), line_text, font=caption_font, fill=(60, 60, 90), anchor="mt")
        
        caption_bottom = caption_y_start + len(caption_lines) * 24 - 4
        stat_y = py + 140
        stat_text = panel["stat"]
        stat_height = 46
        stat_bottom = stat_y + stat_height
        
        print(f"ZONE-CHECK OK - {panel['region']}")
        assert caption_bottom < stat_y - 6, f"Caption overlaps stat in {panel['region']}"
        
        panel_center_x = px + PANEL_WIDTH // 2
        panel_bottom = py + PANEL_HEIGHT
        
        icon_box_x0 = int(panel_center_x - 75)
        icon_box_x1 = int(panel_center_x + 75)
        icon_box_y0 = int(stat_bottom + 8)
        icon_box_y1 = int(panel_bottom - 12)
        
        assert stat_bottom + 8 <= icon_box_y0, f"Icon box y0 too low in {panel['region']}"
        
        box_w = icon_box_x1 - icon_box_x0
        box_h = icon_box_y1 - icon_box_y0
        
        def pct_to_px(frac):
            x = icon_box_x0 + frac[0] * box_w
            y = icon_box_y0 + frac[1] * box_h
            return int(x), int(y)
        
        def validate_coords(coords):
            for c in coords:
                if isinstance(c, (list, tuple)):
                    if len(c) == 2:
                        x, y = c
                        assert icon_box_x0 <= x <= icon_box_x1, f"Icon x={x} out of box in {panel['region']}"
                        assert icon_box_y0 <= y <= icon_box_y1, f"Icon y={y} out of box in {panel['region']}"
                    else:
                        for coord in c:
                            if isinstance(coord, (int, float)):
                                assert icon_box_x0 <= coord <= icon_box_x1, f"Coord {coord} out of x box in {panel['region']}"
        
        draw.text((px + PANEL_WIDTH // 2, stat_y), stat_text, font=stat_font, fill=(30, 30, 60), anchor="mt")
        
        if panel["icon"] == "missile":
            pts = [
                pct_to_px((0.30, 0.85)),
                pct_to_px((0.55, 0.85)),
                pct_to_px((0.42, 0.45))
            ]
            draw.polygon(pts, fill=(180, 40, 40))
            validate_coords(pts)
            
            line_pts = [pct_to_px((0.50, 0.70)), pct_to_px((0.85, 0.15))]
            draw.line(line_pts, fill=(180, 40, 40), width=4)
            validate_coords(line_pts)
            
            rect_pts = [pct_to_px((0.25, 0.88)), pct_to_px((0.60, 0.98))]
            draw.rectangle(rect_pts, fill=(80, 80, 90))
            validate_coords(rect_pts)
        elif panel["icon"] == "fire":
            e1 = [pct_to_px((0.20, 0.45)), pct_to_px((0.55, 0.95))]
            draw.ellipse(e1, fill=(220, 60, 0))
            validate_coords(e1)
            
            e2 = [pct_to_px((0.45, 0.45)), pct_to_px((0.80, 0.95))]
            draw.ellipse(e2, fill=(255, 120, 0))
            validate_coords(e2)
            
            e3 = [pct_to_px((0.32, 0.05)), pct_to_px((0.68, 0.55))]
            draw.ellipse(e3, fill=(255, 180, 50))
            validate_coords(e3)
            
            e4 = [pct_to_px((0.20, 0.65)), pct_to_px((0.80, 0.95))]
            draw.rectangle(e4, fill=(80, 80, 90))
            validate_coords(e4)
        elif panel["icon"] == "star":
            cx, cy = pct_to_px((0.50, 0.50))
            outer_r = 0.42 * min(box_w, box_h) / 2
            inner_r = 0.18 * min(box_w, box_h) / 2
            points = []
            for i in range(10):
                angle = i * 36
                rad = math.radians(angle - 90)
                r = outer_r if i % 2 == 0 else inner_r
                px = cx + r * math.cos(rad)
                py = cy + r * math.sin(rad)
                points.append((int(px), int(py)))
            draw.polygon(points, fill=(255, 190, 0))
            validate_coords(points)
        elif panel["icon"] == "jet":
            pts = [
                pct_to_px((0.15, 0.55)),
                pct_to_px((0.85, 0.30)),
                pct_to_px((0.85, 0.75))
            ]
            draw.polygon(pts, fill=(30, 100, 180))
            validate_coords(pts)
            
            sq = [pct_to_px((0.62, 0.45)), pct_to_px((0.78, 0.65))]
            draw.rectangle(sq, fill=(180, 180, 200))
            validate_coords(sq)
            
            for fy in [0.15, 0.95]:
                arc_pt = [pct_to_px((0.30, fy)), pct_to_px((0.85, fy))]
                draw.arc(arc_pt, 0, 180, fill=(30, 100, 180), width=3)
                validate_coords(arc_pt)
        elif panel["icon"] == "virus":
            c1 = pct_to_px((0.35, 0.55))
            r1 = int(0.22 * box_h / 2)
            e1 = [c1[0] - r1, c1[1] - r1, c1[0] + r1, c1[1] + r1]
            draw.ellipse(e1, fill=(200, 40, 40))
            validate_coords(e1)
            
            c2 = pct_to_px((0.62, 0.35))
            r2 = int(0.16 * box_h / 2)
            e2 = [c2[0] - r2, c2[1] - r2, c2[0] + r2, c2[1] + r2]
            draw.ellipse(e2, fill=(200, 40, 40))
            validate_coords(e2)
            
            c3 = pct_to_px((0.55, 0.72))
            r3 = int(0.12 * box_h / 2)
            e3 = [c3[0] - r3, c3[1] - r3, c3[0] + r3, c3[1] + r3]
            draw.ellipse(e3, fill=(180, 50, 50))
            validate_coords(e3)
            
            draw.line([pct_to_px((0.65, 0.35)), pct_to_px((0.80, 0.20))], fill=(200, 40, 40), width=3)
            draw.line([pct_to_px((0.80, 0.20)), pct_to_px((0.92, 0.15))], fill=(200, 40, 40), width=3)
            draw.line([pct_to_px((0.65, 0.35)), pct_to_px((0.85, 0.50))], fill=(200, 40, 40), width=3)
            validate_coords([pct_to_px((0.65, 0.35)), pct_to_px((0.80, 0.20)), pct_to_px((0.92, 0.15)), pct_to_px((0.85, 0.50))])
        elif panel["icon"] == "mountain":
            pts = [
                pct_to_px((0.15, 0.95)),
                pct_to_px((0.45, 0.20)),
                pct_to_px((0.65, 0.55)),
                pct_to_px((0.80, 0.35)),
                pct_to_px((0.90, 0.95))
            ]
            draw.polygon(pts, fill=(60, 60, 80))
            validate_coords(pts)
            
            rect = [pct_to_px((0.12, 0.92)), pct_to_px((0.92, 0.98))]
            draw.rectangle(rect, fill=(80, 80, 90))
            validate_coords(rect)
        
        print(f"ICON-BOX OK - {panel['region']}")
        
    print(f"TEXT-FIT OK - widest line width = {max_text_width}")
    
    img.save("/home/hatch/workspace/makefun/iso/news1205/repo/entry.png", "PNG")
    return img

if __name__ == "__main__":
    draw_image()