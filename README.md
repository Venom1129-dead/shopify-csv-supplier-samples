# Shopify Supplier CSV Samples & Weight/Handle Fixer

Free sample scripts and reference templates for Shopify merchants and agencies dealing with messy wholesale/dropship supplier CSVs (Faire, AliExpress, Doba, CJ).

## Common Shopify CSV Import Errors Fixed Here
1. **Unconverted Weights (`Variant Grams`)**: Converts `lbs`, `oz`, and `kg` into integer grams.
2. **Invalid URL `Handle`s**: Converts raw product titles into lowercase hyphenated Shopify slugs.
3. **Multi-Image Galleries**: Explodes comma/pipe/semicolon image lists into sequential `Image Position` rows.

## Quick Python Weight Helper
Run `python fix_weights.py` for a single-column weight conversion example.

## Want the Full 50,000-Row 1-Click Offline Browser App?
- **100% Client-Side** (Web Worker — supplier pricing never leaves your browser)
- **Fuzzy Header Auto-Mapping + 1,000-SKU Image Parity**
- **$24.99 One-Time** (30-day zero-risk refund guarantee)

-> **Download on Gumroad:** https://venomous330.gumroad.com/l/ybgtxg
