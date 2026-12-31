"""Render the @soloaimentor carousels in the Reel look. Output: carousels/<post>/slide_NN.png + grid preview + zip."""
import json, os, shutil, sys
sys.path.insert(0, "/home/claude/reel")
from posts_content import POSTS
from playwright.sync_api import sync_playwright
from PIL import Image

KIT = os.path.dirname(os.path.abspath(__file__)); OUT = f"{KIT}/carousels"
SHORT = {"01_start_here": "AI for *solo* businesses", "02_ask_for_a_week": "Ask Claude for a *week*", "03_tool_stack": "The *4-tool* stack",
         "04_spend_less_on_ai": "Stop wasting your *best AI*", "05_check_demand": "Check demand *first*", "06_never_take_notes": "No more *call notes*",
         "07_weekly_review": "The *15-min* weekly review", "08_five_prompts": "*5 prompts* to save", "09_ai_remembers_you": "Make AI *remember* you"}
COLOR = {"START HERE": "orange", "CONTENT": "lime", "TOOLS": "cyan", "SPEND LESS ON AI": "coral", "RESEARCH": "vio",
         "ADMIN ON AUTOPILOT": "cyan", "PLANNING": "green", "QUICK WINS": "lime", "SETUP": "orange"}
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
covers = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--force-color-profile=srgb"])
    pg = b.new_page(viewport={"width": 1080, "height": 1350}); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(f"file://{KIT}/carousel.html"); pg.wait_for_function("window.READY === true"); pg.evaluate("document.fonts.ready")
    for pi, post in enumerate(POSTS):
        slug = post["slug"]; os.makedirs(f"{OUT}/{slug}")
        tag = post["slides"][0]["tag"]; color = COLOR.get(tag, "lime"); n = len(post["slides"])
        for si, s in enumerate(post["slides"]):
            s = dict(s)
            if s["type"] == "cover": s["short"] = SHORT[slug]; s["sub"] = s["hook"].replace("*", "")
            pg.evaluate("d => window.render(d)", {"slide": s, "index": si, "total": n, "color": color, "gear": (pi * 13 + si * 7) % 45})
            path = f"{OUT}/{slug}/slide_{si + 1:02d}.png"; pg.screenshot(path=path)
            if si == 0: covers.append(path)
        print("rendered", slug, n)
    b.close()
if errs: print("ERRORS", errs)
tw, th, gap = 360, 450, 6
g = Image.new("RGB", (3 * tw + 2 * gap, 3 * th + 2 * gap), (255, 255, 255))
for k, path in enumerate(reversed(covers)):
    r, c = divmod(k, 3); g.paste(Image.open(path).convert("RGB").resize((tw, th), Image.LANCZOS), (c * (tw + gap), r * (th + gap)))
g.save(f"{OUT}/grid_preview.png")
shutil.copy("/home/claude/reel/posts/captions.md", f"{OUT}/captions.md")
shutil.make_archive(f"{KIT}/soloaimentor_carousels_v2", "zip", OUT)
print("done")
