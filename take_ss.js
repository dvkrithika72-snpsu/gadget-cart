const puppeteer = require('puppeteer');
(async () => {
  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  
  await page.goto('file:///c:/Users/Krithika D V/Documents/iot_marketplace/index.html', { waitUntil: 'domcontentloaded' });
  
  await page.waitForSelector('input[type="text"]');
  await page.type('input[type="text"]', 'Krithika D.V');
  await page.type('input[type="password"]', 'password123');
  
  await page.evaluate(() => {
    const btns = Array.from(document.querySelectorAll('button'));
    const loginBtn = btns.find(b => b.innerText.includes('Login Operator Node'));
    if (loginBtn) loginBtn.click();
  });
  
  await new Promise(r => setTimeout(r, 1000));
  await page.screenshot({ path: 'post_login_1.png' });
  
  await new Promise(r => setTimeout(r, 1000));
  await page.screenshot({ path: 'post_login_2.png' });
  
  await browser.close();
})();
