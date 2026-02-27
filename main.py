import asyncio
import os
import random
from datetime import datetime
from core.scraper import OfficeMartUltra
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from fpdf import FPDF
from fpdf.enums import XPos, YPos

console = Console()

def generate_pdf(data):
    pdf = FPDF()
    pdf.add_page()
    
    # Updated Branding for Kings Paper Works
    pdf.set_fill_color(24, 24, 27) # Modern Dark Theme
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("helvetica", 'B', 16)
    pdf.cell(190, 15, "KINGS PAPER WORKS INTEL REPORT 2026", align='C', fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    
    pdf.ln(10)
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("helvetica", 'B', 10)
    
    # Table Header
    pdf.set_fill_color(220, 220, 220)
    pdf.cell(40, 10, " SECTION", border=1, fill=True)
    pdf.cell(110, 10, " PRODUCT DESCRIPTION", border=1, fill=True)
    pdf.cell(40, 10, " PRICE (KSH)", border=1, fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    
    pdf.set_font("helvetica", size=9)
    for row in data:
        # Clean special characters for PDF encoding
        name = row['Item'].encode('latin-1', 'replace').decode('latin-1')
        pdf.cell(40, 10, f" {row['Section']}", border=1)
        pdf.cell(110, 10, f" {name[:60]}", border=1)
        pdf.cell(40, 10, f" {row['Price']}", border=1, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    
    # --- COLLISION DETECTION LOGIC ---
    base_filename = "Kings_Market_Intel"
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    final_path = f"{base_filename}_{timestamp}.pdf"
    
    try:
        pdf.output(final_path)
        return final_path
    except PermissionError:
        # If the file is open, generate a unique random version
        fallback = f"{base_filename}_v{random.randint(100, 999)}.pdf"
        pdf.output(fallback)
        return fallback

async def run_suite():
    console.print(Panel("[bold white]KINGS PAPER WORKS GHOST PROTOCOL v5.0[/bold white]", 
                        subtitle="Polymorphic Stealth Active", 
                        border_style="bright_blue"))
    
    engine = OfficeMartUltra()
    data = await engine.scrape(console.print)

    if not data:
        console.print(Panel("[bold red]❌ SECURITY ALERT: SITE SHIELD ACTIVE[/bold red]\nFirewall holding firm. Solve the manual challenge in the browser.", 
                            title="CRITICAL ERROR"))
        return

    # --- POLYMORPHIC DEDUPLICATION ---
    # Removes the duplicate items seen in your last run
    data = list({v['Item']: v for v in data}.values())

    table = Table(title=f"Archived {len(data)} Unique Items", border_style="blue", header_style="bold cyan")
    table.add_column("Category", style="dim")
    table.add_column("Product Name")
    table.add_column("Current Price", style="green")

    for entry in data[:20]:
        table.add_row(entry["Section"], entry["Item"], entry["Price"])

    console.print(table)
    
    # Generate and notify
    pdf_file = generate_pdf(data)
    console.print(f"[bold green]✔ INTEL REPORT GENERATED: {pdf_file}[/bold green]")
    
    # Open the PDF automatically (Windows)
    os.startfile(pdf_file)

if __name__ == "__main__":
    asyncio.run(run_suite())