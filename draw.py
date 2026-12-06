from PIL import Image, ImageDraw, ImageFont
import os

def draw_image():
    SIZE = 1024
    MARGIN = 30
    TITLE_HEIGHT = 100
    PANEL_WIDTH = (SIZE - 2 * MARGIN) // 2
    PANEL_HEIGHT = (SIZE - TITLE_HEIGHT - 2 * MARGIN) // 3
    
    img = Image.new('RGB', (SIZE, SIZE), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
    region_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
    headline_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
    caption_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
    
    draw.rectangle([0, 0, SIZE, TITLE_HEIGHT], fill=(30, 30, 60))
    draw.text((SIZE // 2 - 350, 25), "THE WORLD ON SATURDAY 5 DECEMBER 2026", font=title_font, fill=(255, 255, 255))
    
    panels = [
        {
            "region": "UKRAINE",
            "headline": "Russian Drone Barrage Hits Kyiv and Dam",
            "caption": "At least 12 killed, 123 drones and 25 missiles launched",
            "x": MARGIN, "y": TITLE_HEIGHT + MARGIN,
            "icon": "missile"
        },
        {
            "region": "CHINA",
            "headline": "Tunnel Fire Kills 26 in Fujian Highway",
            "caption": "Trapped passengers die in highway tunnel blaze",
            "x": MARGIN + PANEL_WIDTH, "y": TITLE_HEIGHT + MARGIN,
            "icon": "fire"
        },
        {
            "region": "USA",
            "headline": "Fort Hood Shooter Executed by Firing Squad",
            "caption": "First US military execution since 1961",
            "x": MARGIN, "y": TITLE_HEIGHT + MARGIN + PANEL_HEIGHT,
            "icon": "star"
        },
        {
            "region": "HORMUZ",
            "headline": "US F-16 Crashes, Pilot Rescued by Drone Boat",
            "caption": "Iran sea drone destroyed near Strait of Hormuz",
            "x": MARGIN + PANEL_WIDTH, "y": TITLE_HEIGHT + MARGIN + PANEL_HEIGHT,
            "icon": "jet"
        },
        {
            "region": "AFRICA",
            "headline": "Ebola Outbreak Tops 12,500 Cases, 6,166 Dead",
            "caption": "Multi-country outbreak spreads across continent",
            "x": MARGIN, "y": TITLE_HEIGHT + MARGIN + 2 * PANEL_HEIGHT,
            "icon": "virus"
        },
        {
            "region": "PAKISTAN",
            "headline": "Mine Siege Ends with 8 Hostages Dead",
            "caption": "7 gunmen killed after Reko Diq mine attack",
            "x": MARGIN + PANEL_WIDTH, "y": TITLE_HEIGHT + MARGIN + 2 * PANEL_HEIGHT,
            "icon": "mountain"
        }
    ]
    
    for panel in panels:
        px, py = panel["x"], panel["y"]
        draw.rectangle([px, py, px + PANEL_WIDTH, py + PANEL_HEIGHT], fill=(248, 248, 250), outline=(180, 180, 190))
        
        draw.text((px + 15, py + 12), panel["region"], font=region_font, fill=(80, 80, 100))
        
        draw.text((px + 15, py + 42), panel["headline"], font=headline_font, fill=(30, 30, 60))
        
        caption_y = py + 90
        draw.text((px + 15, caption_y), panel["caption"], font=caption_font, fill=(60, 60, 90))
        
        icon_x = px + PANEL_WIDTH - 60
        icon_y = py + 60
        
        if panel["icon"] == "missile":
            draw.polygon([(icon_x, icon_y), (icon_x + 14, icon_y + 10), (icon_x + 8, icon_y + 0)], fill=(180, 40, 40))
            draw.line([icon_x + 10, icon_y + 4, icon_x + 28, icon_y - 12], fill=(180, 40, 40), width=4)
            draw.rectangle([icon_x - 4, icon_y + 10, icon_x + 22, icon_y + 16], fill=(80, 80, 90))
        elif panel["icon"] == "fire":
            draw.ellipse([icon_x - 12, icon_y, icon_x + 2, icon_y + 18], fill=(220, 60, 0))
            draw.ellipse([icon_x + 2, icon_y, icon_x + 26, icon_y + 18], fill=(255, 120, 0))
            draw.ellipse([icon_x, icon_y - 20, icon_x + 24, icon_y], fill=(255, 180, 50))
            draw.rectangle([icon_x - 16, icon_y + 18, icon_x + 30, icon_y + 28], fill=(80, 80, 90))
        elif panel["icon"] == "star":
            cx, cy = icon_x + 11, icon_y + 9
            points = [(cx, cy - 12), (cx + 4, cy - 4), (cx + 14, cy - 4), (cx + 7, cy), (cx + 9, cy + 10), (cx, cy + 5), (cx - 9, cy + 10), (cx - 7, cy), (cx - 14, cy - 4), (cx - 4, cy - 4)]
            draw.polygon(points, fill=(255, 190, 0))
        elif panel["icon"] == "jet":
            draw.polygon([(icon_x, icon_y + 7), (icon_x + 24, icon_y + 2), (icon_x + 24, icon_y + 14)], fill=(30, 100, 180))
            draw.arc([icon_x + 18, icon_y - 6, icon_x + 36, icon_y + 10], 0, 180, fill=(30, 100, 180), width=3)
            draw.rectangle([icon_x + 20, icon_y + 6, icon_x + 28, icon_y + 14], fill=(180, 180, 200))
        elif panel["icon"] == "virus":
            draw.ellipse([icon_x - 10, icon_y, icon_x + 6, icon_y + 20], fill=(200, 40, 40))
            draw.ellipse([icon_x + 6, icon_y - 10, icon_x + 26, icon_y], fill=(200, 40, 40))
            draw.line([icon_x + 14, icon_y + 5, icon_x + 30, icon_y + 18], fill=(200, 40, 40), width=3)
        elif panel["icon"] == "mountain":
            draw.line([icon_x, icon_y + 20, icon_x + 14, icon_y + 2], fill=(80, 80, 120), width=3)
            draw.line([icon_x + 14, icon_y + 2, icon_x + 28, icon_y + 8], fill=(80, 80, 120), width=3)
            draw.line([icon_x + 28, icon_y + 8, icon_x + 28, icon_y + 28], fill=(80, 80, 120), width=3)
    
    img.save("/home/hatch/workspace/makefun/iso/news1205/repo/entry.png", "PNG")
    return img

if __name__ == "__main__":
    draw_image()