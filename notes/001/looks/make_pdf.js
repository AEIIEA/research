// Prints the traditional page to a PDF. Scripts off, no network, Letter, 1 inch margins,
// the page number centred at the foot, and structure tags (headings, tables, links) for a screen reader.  node make_pdf.js IN.html OUT.pdf ["MOCK MARK"]
// With a third argument, that mark is printed at the head of every page, in the colour given fourth
// (the builder passes it from palette.json).
const { chromium } = require('playwright');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
(async () => {
  const [input, output, mark, markColour] = process.argv.slice(2);
  const browser = await chromium.launch();
  const context = await browser.newContext({ javaScriptEnabled: false, offline: true });
  const page = await context.newPage();
  await page.goto('file://' + input);
  const head = mark
    ? '<div style="width:100%;text-align:center;font-family:Liberation Sans,Arial,sans-serif;font-size:8px;font-weight:bold;color:' + (markColour || '#a00000') + ';letter-spacing:.06em;">' + esc(mark) + '</div>'
    : '<span></span>';
  await page.pdf({
    path: output, format: 'Letter', printBackground: true, displayHeaderFooter: true, tagged: true,
    headerTemplate: head,
    footerTemplate: '<div style="width:100%;text-align:center;font-family:Liberation Serif,serif;font-size:9px;"><span class="pageNumber"></span></div>',
    margin: { top: '1in', bottom: '1in', left: '1.05in', right: '1.05in' },
  });
  await browser.close();
})().catch(e => { console.error(String(e)); process.exit(1); });
