// Optional browser verification; Playwright is a development tool, not a CLI dependency.
const { chromium } = require('playwright');
const fs = require('fs');
const os = require('os');
const path = require('path');
const cp = require('child_process');
const assert = require('assert');
(async () => {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'cairn-browser-'));
  const cli = path.resolve(__dirname, '../cairn');
  const python = process.env.PYTHON || 'python3';
  const run = (...args) => cp.execFileSync(python, [cli, ...args], { cwd: root });
  let browser;
  let server;
  try {
    cp.execFileSync('git', ['init', '-q', root]);
    cp.execFileSync('git', ['-C', root, 'config', 'user.name', 'Browser test']);
    cp.execFileSync('git', ['-C', root, '-c', 'user.email=test@example.invalid', 'commit', '--allow-empty', '-qm', 'Initial']);
    run('init'); run('new', 'Browser task', '--acceptance', 'Status persists.');
    fs.appendFileSync(path.join(root, '.cairn/DECISIONS.md'), '\n<script>window.PWNED=true</script>\n');
    browser = await chromium.launch({ headless: true, ...(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {}) });
    for (const mode of ['ask', 'edits', 'all']) {
      // Bind a free kernel-assigned port; consume CLI's startup line.
      server = cp.spawn(python, ['-u', cli, 'serve', '--port', '0', '--allow', mode], { cwd: root });
      let output = '';
      const url = await new Promise((resolve, reject) => {
        const timer = setTimeout(() => reject(Error('server startup timed out')), 10000);
        server.stdout.on('data', data => {
          output += data.toString();
          const match = output.match(/cairn serve: (http:\/\/127\.0\.0\.1:\d+)/);
          if (match) { clearTimeout(timer); resolve(match[1]); }
        });
        server.on('exit', code => { clearTimeout(timer); reject(Error('server exited ' + code)); });
      });
      const page = await browser.newPage();
      const errors = [];
      page.on('pageerror', error => errors.push(error.message));
      await page.goto(url + '/legacy');
      await page.locator('.item .row').first().focus();
      await page.keyboard.press('Enter');
      await page.locator('.detail .set button').first().waitFor();
      if (mode === 'ask') {
        assert(await page.locator('.detail .set button').first().isDisabled());
      } else {
        await page.locator('.detail .set button').nth(2).click();
        await page.waitForFunction(() => !Object.keys(state.pending).length && state.issues[0].status === 'closed');
        const data = JSON.parse(run('show', '1', '--json'));
        assert.equal(data.status, 'closed');
      }
      await page.getByText('Project documents', { exact: true }).click();
      await page.locator('#documents button').filter({ hasText: '.cairn/DECISIONS.md' }).focus();
      await page.keyboard.press('Enter');
      await page.waitForFunction(() => document.querySelector('#documentText').textContent.includes('window.PWNED'));
      assert.equal(await page.evaluate(() => window.PWNED), undefined);
      await page.setViewportSize({ width: 390, height: 844 });
      assert(await page.locator('summary').isVisible());
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
      assert.deepEqual(errors, []);
      await page.close();
      await new Promise(resolve => { server.on('exit', resolve); server.kill('SIGINT'); });
      server = null;
      run('reopen', '1');
    }
    console.log('PASS: ask/edits/all, persisted status, project documents, safe text rendering, mobile width, no page errors.');
  } finally {
    if (server) server.kill('SIGINT');
    if (browser) await browser.close();
    fs.rmSync(root, { recursive: true, force: true });
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
