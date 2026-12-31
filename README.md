# A0 sewing pattern print check

Before you print a whole sewing pattern, check a sheet with a ruler. The two free test pages below help spot a printer silently shrinking a PDF or stretching one axis. You don't need an account or sewing software.

**[A4 test page](check-A4.pdf) · [US Letter test page](check-Letter.pdf) · [Try the five-piece layout in your browser](https://sheettuck.comet-mink-8698.chatgpt.site/preview?utm_source=github)**

## Check the printer first

1. Download the file matching the paper in your printer. Choose **Actual size / 100%**. Turn off Fit and Shrink.
2. Measure the square between line centers, horizontally and vertically. Each side should be 100 mm. The second bar is exactly 2 inches (50.8 mm).
3. If both axes are off, check the paper size and driver settings. Try the test again. If only one axis is off, try another printer or viewer before changing your pattern.
4. The test only checks that printer, viewer and paper combination. Ask a copy shop to check the scale on the actual A0 print. Measure the pattern's own reference before cutting fabric.

## Try a small project on a fabric scrap

Open the free tissue sleeve in [A4](https://sheettuck.comet-mink-8698.chatgpt.site/patterns?utm_source=github#tissue-A4) or [US Letter](https://sheettuck.comet-mink-8698.chatgpt.site/patterns?utm_source=github#tissue-Letter). The page also has a bookmark and coaster. Choose your paper size and print page 1 at **100%**. On these patterns the small square measures **25 mm** each way and the bar measures **100 mm**. Stop if either measurement is off. Page 2 has the sewing steps.

For the sleeve, enter 280 mm wide and 210 mm long in the scrap checker. Two 140 × 210 mm panels fit exactly side by side with the grain along the length. At 279 mm wide only one fits. Allow extra fabric for trimming and check a paper mock-up against your tissue pack. These patterns have been measured digitally and still need physical print and sewing tests.

## When the pieces you need are scattered across three sheets

![Five selected pieces assembled on one A0 sheet](example.png)

Compare the [three-sheet exercise](original.pdf) with the [one-sheet result](repacked.pdf). The sample is for layout practice only. It is not a garment pattern.

Choose the pieces for the view you're making. Include grainlines, seam allowances, notches and reference marks. If your shop charges per sheet, multiply the number of sheets saved by your price per sheet. Check minimum charges before ordering.

At US$4 per A0 sheet, these three pages cost $12. The repacked page costs $4, saving $8 on printing, or $2.01 after the $5.99 app purchase. [Try your shop’s rate](https://sheettuck.comet-mink-8698.chatgpt.site/patterns?utm_source=github#copyshop). Excludes fees, minimum charges and shipping. Each small project above already fits one sheet.

I made [SheetTuck](https://sheettuck.comet-mink-8698.chatgpt.site/?utm_source=github) for this step. The browser preview is free and keeps your PDFs on your device. The offline app with 200 dpi PDF export costs US$5.99 once for personal use. Skip it if your existing layout already fits on one sheet.

## Rebuild the two test pages

Run `python -m pip install reportlab`, then `python make_checks.py`. The generator needs no network access. You can print and share these two test sheets freely. No customer files are included.
