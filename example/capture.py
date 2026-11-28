#!/usr/bin/env python3
"""
Captura screenshots full-page das páginas do Painel Carango.
Arquivos gerados em example/:
  - full_index.png          (index.html, com seção metodologia expandida)
  - painel_consumo_top.png  (painel_consumo.html — topo: resumo / veredito / simuladores)
  - painel_consumo_mid.png  (painel_consumo.html — meio: gráficos)
  - painel_consumo_bot.png  (painel_consumo.html — fundo: tabelas postos e histórico)
"""
import asyncio
import os
from pathlib import Path
from playwright.async_api import async_playwright

BASE = Path(__file__).resolve().parent.parent
OUT  = Path(__file__).parent
W    = 1440   # largura viewport

async def shot(page, path, clip=None):
    await page.screenshot(path=str(path), full_page=(clip is None), clip=clip)
    print(f"  ✓ {path.name}")

async def main():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(headless=True)

        # ── 1. index.html ────────────────────────────────────────────────────
        ctx  = await browser.new_context(viewport={"width": W, "height": 900})
        page = await ctx.new_page()
        await page.goto(f"file://{BASE}/index.html", wait_until="networkidle")
        # Expande a seção de metodologia
        details = page.locator("details#methodologyDetails")
        if await details.count():
            await details.evaluate("el => el.setAttribute('open', '')")
            await page.wait_for_timeout(500)
        await shot(page, OUT / "full_index.png")
        await ctx.close()

        # ── 2. painel_consumo.html ────────────────────────────────────────────
        ctx  = await browser.new_context(viewport={"width": W, "height": 900})
        page = await ctx.new_page()
        await page.goto(f"file://{BASE}/painel_consumo.html", wait_until="networkidle")
        await page.wait_for_timeout(1500)   # aguarda render dos SVGs

        total_h = await page.evaluate("document.documentElement.scrollHeight")
        print(f"  Altura total da página: {total_h}px")

        # Fatia a página em 3 partes iguais (via resize do viewport)
        third = total_h // 3

        # Captura fullpage única
        await shot(page, OUT / "painel_consumo_full.png")

        # Topo — redimensiona viewport para cobrir só o topo e captura fullpage
        await page.set_viewport_size({"width": W, "height": third})
        await page.evaluate("window.scrollTo(0, 0)")
        await page.wait_for_timeout(200)
        await page.screenshot(path=str(OUT / "painel_consumo_top.png"), clip={"x":0,"y":0,"width":W,"height":third})
        print("  ✓ painel_consumo_top.png")

        # Meio
        await page.evaluate(f"window.scrollTo(0, {third})")
        await page.wait_for_timeout(200)
        await page.screenshot(path=str(OUT / "painel_consumo_mid.png"), clip={"x":0,"y":0,"width":W,"height":third})
        print("  ✓ painel_consumo_mid.png")

        # Fundo
        bot_h = total_h - third * 2
        await page.set_viewport_size({"width": W, "height": bot_h})
        await page.evaluate(f"window.scrollTo(0, {third*2})")
        await page.wait_for_timeout(200)
        await page.screenshot(path=str(OUT / "painel_consumo_bot.png"), clip={"x":0,"y":0,"width":W,"height":bot_h})
        print("  ✓ painel_consumo_bot.png")
        await ctx.close()

        await browser.close()
    print("Pronto!")

asyncio.run(main())
