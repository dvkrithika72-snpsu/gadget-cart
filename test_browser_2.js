const puppeteer = require('puppeteer');
const fs = require('fs');

(async () => {
  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  
  let errors = [];
  
  page.on('console', msg => {
    if (msg.type() === 'error') {
      errors.push('BROWSER ERROR: ' + msg.text());
    }
  });

  page.on('pageerror', error => {
    errors.push('PAGE ERROR: ' + error.message);
  });

  try {
    await page.goto('file:///' + __dirname.replace(/\\/g, '/') + '/index.html', { waitUntil: 'networkidle2', timeout: 15000 });
  } catch (e) {
    errors.push('GOTO ERROR: ' + e.message);
  }
  
  await page.screenshot({ path: 'screenshot_test.png' });
  
  fs.writeFileSync('browser_errors.log', errors.join('\n'));
  console.log('Done, saved to browser_errors.log');
  
  await browser.close();
})();
