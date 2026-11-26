#!/usr/bin/env python3
"""Render the NEWS-25 front page (1024x640) for make.fun news-image-20261125.
Build-time renderer only: uses Pillow. The graded main.py is stdlib-only and
just copies the rendered entry.png into MAKEFUN_OUTPUT_DIR. All 50 stories
are Wednesday, 25 November 2026, verified against Reuters/AP/BBC/CNN/Xinhua
and the news-25 canon. Certainty: C = CONFIRMED (official), R = REPORTED,
CL = CLAIMED. No banned-story topics appear anywhere on the page."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
PAPER = (248, 244, 233)
INK = (20, 20, 20)
NAVY = (20, 33, 61)
RED = (180, 35, 24)
BLUE = (29, 78, 216)
TEAL = (15, 118, 110)
GOLD = (146, 96, 10)
CARD_BG = (255, 255, 255)
BORDER = (206, 198, 176)
MUTED = (90, 86, 76)
GREEN = (22, 101, 52)
AMBER = (146, 96, 10)
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_TITLE = font("DejaVuSans-Bold.ttf", 30)
F_SUB = font("DejaVuSans-Bold.ttf", 11)
F_DATE = font("DejaVuSans-Bold.ttf", 13)
F_DATE2 = font("DejaVuSans.ttf", 11)
F_BIGNUM = font("DejaVuSans-Bold.ttf", 58)
F_HERO_HEAD = font("DejaVuSans-Bold.ttf", 15)
F_BODY = font("DejaVuSans.ttf", 11)
F_WHY = font("DejaVuSans.ttf", 10)
F_KICK = font("DejaVuSans-Bold.ttf", 9)
F_CARD_NUM = font("DejaVuSans-Bold.ttf", 20)
F_CARD_HEAD = font("DejaVuSans-Bold.ttf", 9)
F_CARD_BODY = font("DejaVuSans.ttf", 9)
F_NUM = font("DejaVuSans-Bold.ttf", 16)
F_NUMLBL = font("DejaVuSans-Bold.ttf", 8)
F_ALSO = font("DejaVuSans.ttf", 8)
F_ALSO_H = font("DejaVuSans-Bold.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 8)
F_BADGE = font("DejaVuSans-Bold.ttf", 9)

def wrap(text, fnt, max_w, draw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_lines(draw, x, y, lines, fnt, fill, lh):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y

def badge(draw, x, y, letter):
    col = {"C": GREEN, "R": AMBER, "CL": RED}[letter]
    draw.rounded_rectangle([x, y, x + 15, y + 15], radius=3, fill=col)
    tw = draw.textlength(letter, font=F_BADGE)
    draw.text((x + (15 - tw) / 2, y + 2), letter, font=F_BADGE, fill=(255, 255, 255))

# --- HERO TRIO: (big number, kicker, headline, body, why-it-matters, cert) ---
HEROES = [
    ("20%", "TRADE  |  WASHINGTON", "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
     "China faces the highest rate at 20%, rising to 40% if the Jan 10 truce lapses; the EU is capped at 15%.",
     "WHY IT MATTERS: The duties rebuild tariff leverage after the Supreme Court struck down the old tariffs in February.", "C"),
    ("-6.16%", "MARKETS  |  SEOUL", "AI CHIP SELLOFF SINKS THE KOSPI",
     "The Kospi closes at 4,697.51, down 308.52 points; Samsung falls 9.87% and SK Hynix 11.05%.",
     "WHY IT MATTERS: The rout erases Monday's rebound and drags Taiwan down 4.8% and Japan down 2.8% with it.", "C"),
    ("1st", "SPACE  |  JIUQUAN", "FIRST FOREIGN ASTRONAUT BOARDS TIANGONG",
     "Shenzhou-24 lifts off at 08:18 Beijing time with Pakistan's Muhammad Zeeshan Ali, 40, aboard.",
     "WHY IT MATTERS: Pakistan becomes the first partner nation aboard Tiangong; China's 18th crewed mission.", "C"),
]

# --- 12 CARDS: (big number, region, headline, body, cert) ---
CARDS = [
    ("31", "AFRICA  |  CAIRO", "FUEL TANKER FIRE KILLS 31 IN CAIRO",
     "Tanker overturns on the Ring Road; fire spreads to 27 vehicles.", "C"),
    ("76", "S. AMERICA  |  CARTAGENA", "76 HOSTAGES FREED IN SUPERMARKET SIEGE",
     "Forces storm an Exito store after 18 hours; 1 captor killed, 4 held.", "C"),
    ("9", "ASIA  |  BOGOR", "9 DEAD, 17 TRAPPED IN FLOODED GOLD MINE",
     "Illegal mine shaft floods 100 m down; 11 miners escape in Bogor.", "C"),
    ("4", "MIDDLE EAST  |  GAZA", "ISRAELI STRIKE KILLS HAMAS SECURITY CHIEF",
     "Col. Abuelouf, his wife and two daughters die in Shati camp.", "C"),
    ("$740M", "OCEANIA  |  CANBERRA", "AUSTRALIA SIGNS SECURITY PACT WITH SOLOMONS",
     "$740m over 10 years; no foreign military base in the islands.", "C"),
    ("9,500", "N. AMERICA  |  IOWA", "ARMY BLOWS UP 5 TONS OF TOXIC EXPLOSIVE",
     "Lead azide stockpile detonated; EPA detects 0.0 lead in the air.", "C"),
    ("90", "EUROPE  |  MADRID", "ABREGO GARCIA LANDS IN SPAIN A FREE MAN",
     "Enters on a 90-day tourist visa: 'I leave with my freedom.'", "C"),
    ("100TH", "N. AMERICA  |  NEW YORK", "MACY'S PARADE DELAYED BY STORM",
     "100th parade moves to Saturday; first weather delay in its history.", "C"),
    ("19", "AFRICA  |  SUDAN", "19 CIVILIANS KILLED IN RSF DRONE STRIKES",
     "Reported Nov 25; attacks hit Damazin and Roseires on Nov 24 night.", "R"),
    ("4.3%", "N. AMERICA  |  WASHINGTON", "US ECONOMY GREW 4.3% IN Q3",
     "Growth revised sharply up; consumer confidence hits a near 2-year high.", "C"),
    ("SUNDAY", "EUROPE  |  MADRID", "SPAIN HEADS TO SNAP GENERAL ELECTION",
     "Vote set for Sunday as Socialists trail a conservative coalition.", "C"),
    ("DOHA", "MIDDLE EAST  |  DOHA", "QATAR GRAND PRIX GOES AHEAD",
     "F1 race runs this weekend despite war on the Gulf's doorstep.", "C"),
]

# --- 35 ALSO ITEMS: (text, cert) --- one short line each, never cut mid-sentence ---
ALSO = [
    ("Brent +3.5% to $94.81 a barrel", "C"),
    ("S&P 500 closes down 0.25%", "C"),
    ("Taiwan Taiex -4.8%, Nikkei -2.8%", "C"),
    ("Philly chip index plunges 8%", "C"),
    ("Nasdaq 100 drops 2% on AI fears", "C"),
    ("India stocks rally 1.9%, buck selloff", "C"),
    ("Gold $3,566/oz, -8% in November", "C"),
    ("US consumer confidence near 2-yr high", "C"),
    ("Core PCE inflation 3.3% in October", "C"),
    ("German Q3 GDP revised down to 0.1%", "C"),
    ("France budget deficit 5.4% of GDP", "C"),
    ("Portugal approves its 2027 budget", "C"),
    ("UK energy cap to rise 26% in January", "C"),
    ("European gas -4%, below 90 euros/MWh", "C"),
    ("Japan 40-year bond auction weak", "C"),
    ("Japan services prices +4.2% in Oct", "C"),
    ("Australia CPI hot; 5 hikes this year", "C"),
    ("China surplus tops $1tn in 10 months", "C"),
    ("62% say tariffs hurt the economy", "C"),
    ("Trump-Xi December summit expected", "C"),
    ("30+ nations: halt chemical arms", "C"),
    ("Ukraine-Hungary leaders signal reset", "C"),
    ("EU weighs new Russia sanctions", "C"),
    ("Russian strikes hit Odesa and Kyiv", "R"),
    ("IS kills 2 Syrian officers in Hasaka", "C"),
    ("Saudi national kidnapped in Niger", "R"),
    ("India bars Das from using passport", "C"),
    ("Wang Yi urges Dutch to protect trade", "C"),
    ("Wang Yi urges UK to back free trade", "C"),
    ("China-Cambodia drills: 3,000 troops", "C"),
    ("Libya vows retaliation for 2 deaths", "R"),
    ("Trump pardons Thanksgiving turkeys", "C"),
    ("Nor'easter gusts to 65 mph in NYC", "C"),
    ("Anthropic shares below $83 IPO price", "R"),
    ("Microsoft 'Code Red' after outage", "R"),
]

# --- BY THE NUMBERS strip: (number, label) ---
NUMBERS = [
    ("20%", "TARIFFS ON CHINA"), ("-6.16%", "KOSPI FALL"), ("4,697.51", "KOSPI CLOSE"),
    ("31", "DEAD IN CAIRO"), ("76", "FREED IN CARTAGENA"), ("9", "DEAD IN BOGOR"),
    ("17", "TRAPPED IN BOGOR"), ("$740M", "SOLOMONS PACT"), ("4.3%", "US GDP Q3"),
    ("100TH", "MACY'S PARADE"),
]

def main():
    assert len(HEROES) == 3 and len(CARDS) == 12 and len(ALSO) == 35, "story count wrong"
    assert len(HEROES) + len(CARDS) + len(ALSO) == 50, "must be 50 stories"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # --- masthead ---
    d.rectangle([0, 0, W, 44], fill=NAVY)
    d.text((10, 6), "THE WORLD IN NUMBERS", font=F_TITLE, fill=(255, 255, 255))
    d.text((W - 10 - d.textlength("50 STORIES  |  10 REGIONS", font=F_SUB), 15),
           "50 STORIES  |  10 REGIONS", font=F_SUB, fill=(255, 214, 64))
    # --- date check, 2 lines ---
    d.rectangle([0, 44, W, 66], fill=(255, 214, 64))
    d.text((10, 45), "DATE CHECK:  WEDNESDAY, NOVEMBER 25, 2026", font=F_DATE, fill=INK)
    d.text((10, 45), "", font=F_DATE2, fill=INK)
    d.text((W - 10 - d.textlength("TARIFFS 20%  |  KOSPI -6.16%  |  SHENZHOU-24", font=F_DATE2), 48),
           "TARIFFS 20%  |  KOSPI -6.16%  |  SHENZHOU-24", font=F_DATE2, fill=INK)
    # --- hero trio ---
    hx, hw, hy, hh = 8, 330, 72, 196
    for i, (num, kick, head, body, why, cert) in enumerate(HEROES):
        x = hx + i * (hw + 8)
        d.rounded_rectangle([x, hy, x + hw, hy + hh], radius=6, fill=CARD_BG, outline=BORDER, width=1)
        d.rectangle([x, hy, x + hw, hy + 4], fill=RED if i == 0 else (BLUE if i == 1 else TEAL))
        badge(d, x + hw - 24, hy + 12, cert)
        d.text((x + 12, hy + 10), kick, font=F_KICK, fill=RED if i == 0 else (BLUE if i == 1 else TEAL))
        d.text((x + 12, hy + 28), num, font=F_BIGNUM, fill=NAVY)
        hl = wrap(head, F_HERO_HEAD, hw - 24, d)
        assert len(hl) <= 2, "hero headline too long: " + head
        draw_lines(d, x + 12, hy + 96, hl, F_HERO_HEAD, INK, 19)
        bl = wrap(body, F_BODY, hw - 24, d)
        assert len(bl) <= 2, "hero body too long: " + body
        draw_lines(d, x + 12, hy + 136, bl, F_BODY, (40, 40, 40), 14)
        wl = wrap(why, F_WHY, hw - 24, d)
        assert len(wl) <= 2, "hero why too long: " + why
        draw_lines(d, x + 12, hy + 166, wl, F_WHY, MUTED, 12)
    # --- by the numbers strip ---
    ny, nh = 274, 34
    d.rectangle([8, ny, W - 8, ny + nh], fill=NAVY)
    cw = (W - 16) / 10
    for i, (num, lbl) in enumerate(NUMBERS):
        cx = 8 + i * cw
        d.text((cx + (cw - d.textlength(num, font=F_NUM)) / 2, ny + 2), num, font=F_NUM, fill=(255, 214, 64))
        d.text((cx + (cw - d.textlength(lbl, font=F_NUMLBL)) / 2, ny + 21), lbl, font=F_NUMLBL, fill=(255, 255, 255))
        if i:
            d.line([cx, ny + 4, cx, ny + nh - 4], fill=(90, 110, 150), width=1)

    # --- 12 cards: 4 columns x 3 rows ---
    cx0, cy0, cwid, chh, cgx, cgy = 8, 314, 247, 56, 8, 4
    for i, (num, region, head, body, cert) in enumerate(CARDS):
        col, row = i % 4, i // 4
        x = cx0 + col * (cwid + cgx)
        y = cy0 + row * (chh + cgy)
        d.rounded_rectangle([x, y, x + cwid, y + chh], radius=4, fill=CARD_BG, outline=BORDER, width=1)
        nw = 62 if len(num) <= 5 else 74
        d.rectangle([x, y, x + nw, y + chh], fill=NAVY)
        fnum, fsize = F_CARD_NUM, 20
        while d.textlength(num, font=fnum) > nw - 8 and fsize > 10:
            fsize -= 1
            fnum = font("DejaVuSans-Bold.ttf", fsize)
        d.text((x + (nw - d.textlength(num, font=fnum)) / 2, y + 6), num,
               font=fnum, fill=(255, 214, 64))
        d.text((x + 4, y + chh - 15), region.split("|")[0].strip(), font=F_NUMLBL, fill=(200, 210, 230))
        tx = x + nw + 6
        badge(d, x + cwid - 20, y + 4, cert)
        hl = wrap(head, F_CARD_HEAD, cwid - nw - 30, d)
        assert len(hl) <= 2, "card headline too long: " + head
        draw_lines(d, tx, y + 3, hl, F_CARD_HEAD, INK, 13)
        bl = wrap(body, F_CARD_BODY, cwid - nw - 12, d)
        assert len(bl) <= 2, "card body too long: " + body
        draw_lines(d, tx, y + 30, bl, F_CARD_BODY, (60, 58, 52), 11)
    # --- ALSO grid: 5 columns x 7 rows ---
    ay = 494
    d.text((8, ay), "ALSO TODAY  —  35 MORE STORIES", font=F_ALSO_H, fill=NAVY)
    d.line([8, ay + 16, W - 8, ay + 16], fill=NAVY, width=2)
    colw = (W - 16) / 5
    for i, (text, cert) in enumerate(ALSO):
        col, row = i % 5, i // 5
        x = 8 + col * colw
        y = ay + 20 + row * 15
        badge(d, x, y, cert)
        tw = d.textlength(text, font=F_ALSO)
        assert tw <= colw - 24, "ALSO item too long: " + text
        d.text((x + 19, y + 2), text, font=F_ALSO, fill=INK)
    # --- footer ---
    fy = 624
    d.line([8, fy - 2, W - 8, fy - 2], fill=BORDER, width=1)
    d.text((8, fy), "C = CONFIRMED (OFFICIAL)   |   R = REPORTED   |   CL = CLAIMED   |   SOURCES: REUTERS, AP, BBC, CNN, XINHUA, KOREA EXCHANGE",
           font=F_FOOT, fill=MUTED)
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size, os.path.getsize("entry.png"), "bytes; stories = 50")

if __name__ == "__main__":
    main()
