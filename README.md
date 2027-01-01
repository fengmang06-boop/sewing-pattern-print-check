# Sewing pattern print check

## Corner bookmark

**[Download A4](https://raw.githubusercontent.com/fengmang06-boop/sewing-pattern-print-check/main/corner-A4.pdf) · [Download US Letter](https://raw.githubusercontent.com/fengmang06-boop/sewing-pattern-print-check/main/corner-Letter.pdf)**

Make a fabric pocket that slips over a page corner. The free one-page PDF includes all three pieces and sewing steps. Print the original directly. It already fits one sheet. No purchase or sign-in needed.

1. Pick the file that matches the paper in your printer. Save the PDF and print at **Actual size / 100%**, with Fit and Shrink off. Avoid printing the browser page.
2. Measure between line centers. The square in A should be **25 mm in both directions** and the bottom bar **100 mm**. Stop if either is off. Only cut the three large outer squares. Keep the small test square intact.
3. Use three scraps at least **75 × 75 mm** each, plus room to trim. The 7.5 mm seam allowance is included. Fold B with wrong sides together, matching its bottom right corner to the top left. Keep the diagonal fold free. Leave the marked 36 mm gap when sewing, then turn and close it. The target is 60 × 60 mm before accounting for fabric thickness. Digitally checked only. No physical print or sewing test yet.

### Why did my layout grow to two sheets?

On desktop Chrome or Edge, [open the free preview](https://sheettuck.comet-mink-8698.chatgpt.site/preview?utm_source=github), choose **Open PDFs**, load the bookmark you saved, and set **Paper** to match. The initial apron example will be replaced. Drag a rough box around each piece, then select its row to enter the bounds below. X and Y measure from the page's top left in millimeters. Use the same values on either paper size.

| Piece | X | Y | Width | Height |
|---|---:|---:|---:|---:|
| A · Front | 15 | 41 | 85 | 85 |
| B · Pocket | 110 | 41 | 85 | 85 |
| C · Back | 15 | 136 | 85 | 85 |

**Check your result.** With 5 mm of clear space around each piece, expect one sheet and no cost change. Now subtract 2.5 from each X and Y and set every width and height to 90. Only the surrounding blank space changes.

| Selection | A4 | US Letter |
|---|---:|---:|
| Three 85 mm boxes | 1 sheet | 1 sheet |
| Three 90 mm boxes | 2 sheets | 1 sheet |

With 14 mm margins, the usable width is 182 mm on A4 and 187.9 mm on Letter. Two 90 mm boxes plus a 6 mm gap need 186 mm. They fit side by side only on Letter. A stack of three needs 282 mm, more than A4's usable 269 mm. Reduce blank space only. Never cut away seam allowances, marks or labels to make a piece fit.

This exercise selects the pattern pieces only. Keep the original for instructions. The preview has no export and selections disappear on reload. The paid app flattens visible layers at 200 dpi. The original vector outlines measure 75 mm. In this test the exported raster line centers measured about 74.95–74.97 mm digitally. Recheck the printed sheet with a ruler.

## Test a printer before printing an A0 pattern

The two test pages below help spot a printer silently shrinking a PDF or stretching one axis. You don't need an account or sewing software.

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
