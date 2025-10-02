import asyncio
from playwright.async_api import async_playwright
import os

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # Verify index.html
        index_path = "file://" + os.path.abspath("index.html")
        await page.goto(index_path)
        await page.screenshot(path="jules-scratch/verification/portfolio.png")

        # Verify resume.html
        resume_path = "file://" + os.path.abspath("resume.html")
        await page.goto(resume_path)
        await page.screenshot(path="jules-scratch/verification/resume.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())