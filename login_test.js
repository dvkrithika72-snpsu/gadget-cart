const puppeteer = require('puppeteer');
(async () => {
  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  let logs = [];
  page.on('console', msg => logs.push('[' + msg.type() + '] ' + msg.text()));
  page.on('pageerror', error => logs.push('[PAGE ERROR] ' + error.stack));
  
  await page.goto('file:///c:/Users/Krithika D V/Documents/iot_marketplace/index.html', { waitUntil: 'domcontentloaded' });
  
  // Wait for login screen
  await page.waitForSelector('input[type="text"]');
  
  // Login as customer
  await page.type('input[type="text"]', 'Krithika D.V');
  await page.type('input[type="password"]', 'password123');
  
  // Click login
  await page.evaluate(() => {
    const btns = Array.from(document.querySelectorAll('button'));
    const loginBtn = btns.find(b => b.innerText.includes('Login Operator Node'));
    if (loginBtn) loginBtn.click();
  });
  
  // Wait a bit to see if it blinks or loops
  await new Promise(r => setTimeout(r, 4000));
  
  require('fs').writeFileSync('react_login_test.log', logs.join('\n'));
  await browser.close();
})();
