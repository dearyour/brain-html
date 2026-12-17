// Run with Chrome installed and playwright-core in the given dependency folder.
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import path from 'node:path';
import { test } from 'node:test';

const require = createRequire(path.resolve(process.argv[2] ?? process.cwd(), 'package.json'));
const { chromium } = require('playwright-core');
const gallery = new URL('../assets/examples/style-gallery.html', import.meta.url);

for (const width of [1440, 390]) {
  test(`Brain directory at ${width}px`, async t => {
    const browser = await chromium.launch({ channel: 'chrome' });
    t.after(() => browser.close());
    const page = await browser.newPage({
      viewport: { width, height: 900 },
      reducedMotion: width === 390 ? 'reduce' : 'no-preference',
    });
    page.setDefaultTimeout(5000);
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('console', message => {
      if (message.type() === 'error') errors.push(message.text());
    });
    await page.goto(gallery.href);
    for (const mode of ['방사형', '신경망']) {
      if (mode === '신경망') await page.getByText(mode, { exact: true }).click();
      const search = page.getByLabel('목록 검색');
      const type = page.getByLabel('목록 유형');
      await search.fill('분석가 영업');
      await page.getByTitle('그래프에서 영업 분석가 보기').waitFor();
      assert.equal(await page.locator('button[title^="그래프에서 "]').count(), 1);
      await search.press('Escape');
      assert.equal(await search.inputValue(), '');
      await type.selectOption('tool');
      await page.getByTitle('그래프에서 영업 분석표 보기').waitFor();
      await search.fill('분석가');
      await page.getByText('목록 필터 초기화').click();
      assert.equal(await type.inputValue(), 'all');
      assert.equal(await search.inputValue(), '');
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
      await search.fill('영업 분석가');
      await search.press('Enter');
      await page.getByText('지시사항', { exact: true }).first().waitFor();
    }
    assert.deepEqual(errors, []);
  });
}
