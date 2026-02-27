import asyncio
import os
import random
from camoufox.async_api import AsyncCamoufox

class OfficeMartUltra:
    def __init__(self):
        # Target: Kings Paper Works (Maintaining class name for consistency)
        self.base_url = "https://kingspaperworks.com"
        self.sections = {
            "Stationery": "product-category/stationeries/",
            "Laptops": "product-category/laptops/",
            "Furniture": "product-category/furniture/"
        }
        # Unique session directory for Kings to avoid cookie conflicts
        self.session_dir = os.path.join(os.getcwd(), "kings_intel_profile")

    async def scrape(self, console_callback):
        if not os.path.exists(self.session_dir):
            os.makedirs(self.session_dir)

        results = []
        async with AsyncCamoufox(
            user_data_dir=self.session_dir,
            headless=False,
            persistent_context=True,
            humanize=True,
            i_know_what_im_doing=True # Resolves the WAF detection warning
        ) as browser:
            page = browser.pages[0] if browser.pages else await browser.new_page()

            for name, path in self.sections.items():
                console_callback(f"[bold cyan]🔍 Kings Ghost Scan:[/bold cyan] {name}...")
                try:
                    # 1. Human-Mimicry Navigation
                    await asyncio.sleep(random.uniform(3, 6))
                    await page.goto(f"{self.base_url}/{path}", wait_until="domcontentloaded", timeout=90000)
                    
                    # 2. WAIT FOR RENDER
                    # Kings uses Turnstile; we wait for the products to actually appear in the DOM
                    try:
                        await page.wait_for_selector(".product, .type-product, .entry-title", timeout=15000)
                    except:
                        console_callback("[bold yellow]⚠ Interaction Required: Solve the 'Human' box if visible![/bold yellow]")
                        await asyncio.sleep(10) # 10s window for manual click

                    # 3. POLYMORPHIC SEMANTIC EXTRACTION
                    # This logic finds anything that looks like a product regardless of class names
                    items = await page.evaluate("""() => {
                        const products = [];
                        // Target common WooCommerce and generic product containers
                        const cards = document.querySelectorAll('li.product, div.product, .product-inner, .type-product');
                        
                        cards.forEach(card => {
                            const title = card.querySelector('.woocommerce-loop-product__title, h2, h3, .entry-title')?.innerText.trim();
                            const price = card.querySelector('.price, .woocommerce-Price-amount, bdi')?.innerText.trim();
                            
                            if (title && price) {
                                products.push({ title, price });
                            }
                        });
                        return products;
                    }""")

                    if not items:
                        console_callback(f"[bold yellow]⚠ Shielded on {name}. Site rendered empty grid.[/bold yellow]")
                    
                    for item in items:
                        results.append({"Section": name, "Item": item['title'], "Price": item['price']})

                except Exception:
                    console_callback(f"[bold red]❌ {name} bypass failed.[/bold red]")
                    continue

            return results