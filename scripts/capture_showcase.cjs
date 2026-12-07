/** Capture real browser screenshots of the local, fixture-based README preview.
 * Optional dev dependency: npm install --no-save playwright
 * Then: npx playwright install chromium
 * Run after: python scripts/build_showcase.py
 */
const { chromium } = require('playwright');
const path = require('node:path');
const { pathToFileURL } = require('node:url');

async function main() {
  const root = path.resolve(__dirname, '..');
  const target = path.join(root, 'assets', 'showcase');
  const browser = await chromium.launch({
    headless: true,
    ...(process.env.SHOWCASE_BROWSER_CHANNEL ? { channel: process.env.SHOWCASE_BROWSER_CHANNEL } : {}),
  });
  try {
    const page = await browser.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 1 });
    for (const view of ['before', 'plan', 'after']) {
      const errors = [];
      const onError = error => errors.push(error.message);
      page.on('pageerror', onError);
      await page.goto(`${pathToFileURL(path.join(target, 'index.html')).href}?view=${view}`);
      await page.waitForFunction(() => window.showcaseReady === true);
      await page.evaluate(() => document.fonts.ready);
      const issues = await page.evaluate(() => {
        const issues = [];
        for (const slide of document.querySelectorAll('.slide')) {
          const bounds = slide.getBoundingClientRect();
          for (const item of slide.querySelectorAll('h2, p, th, td, text, .metric-value')) {
            const rect = item.getBoundingClientRect();
            if (rect.left < bounds.left - 1 || rect.right > bounds.right + 1 || rect.bottom > bounds.bottom + 1) {
              issues.push(`${slide.id}: out of bounds: ${item.textContent}`);
            }
          }
          const header = slide.querySelector('.slide-header');
          const body = slide.querySelector('.slide-body');
          if (header && body && header.getBoundingClientRect().bottom > body.getBoundingClientRect().top) {
            issues.push(`${slide.id}: header overlaps body`);
          }
        }
        if (document.documentElement.scrollWidth > innerWidth) issues.push('Horizontal page overflow');
        return issues;
      });
      if (errors.length || issues.length) throw new Error([...errors, ...issues].join('\n'));
      await page.screenshot({ path: path.join(target, `${view}.png`), fullPage: true, animations: 'disabled' });
      console.log(`Captured ${view}.png`);
      page.off('pageerror', onError);
    }
  } finally {
    await browser.close();
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
