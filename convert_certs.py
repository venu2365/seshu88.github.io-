import fitz # PyMuPDF
import asyncio
from playwright.async_api import async_playwright
import os

pdfs = [
    (r"C:\Users\seshu\OneDrive\Desktop\CERTIFICATES\4.pdf", "cert_chatgpt.png"),
    (r"C:\Users\seshu\OneDrive\Desktop\CERTIFICATES\1.pdf", "cert_automata.png"),
    (r"C:\Users\seshu\OneDrive\Desktop\Cloud Computing (2)_compressed.pdf", "cert_cloud.png")
]

for pdf_path, out_name in pdfs:
    try:
        doc = fitz.open(pdf_path)
        page = doc.load_page(0)
        pix = page.get_pixmap(dpi=150)
        pix.save(out_name)
        print(f"Saved {out_name}")
    except Exception as e:
        print(f"Error converting {pdf_path}: {e}")

async def screenshot_url():
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            page = await browser.new_page(viewport={"width": 1280, "height": 800})
            await page.goto("https://www.freecodecamp.org/certification/seshu4477/responsive-web-design")
            # Wait for certificate element if needed, or just network idle
            await page.wait_for_load_state("networkidle")
            await page.screenshot(path="cert_fcc.png", full_page=True)
            await browser.close()
            print("Saved cert_fcc.png")
    except Exception as e:
        print(f"Error screenshotting URL: {e}")

asyncio.run(screenshot_url())
