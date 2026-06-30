const puppeteer = require('puppeteer');

(async () => {
  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  
  page.on('console', msg => {
    if (msg.type() === 'error') {
      console.log('BROWSER ERROR:', msg.text());
    }
  });

  page.on('pageerror', error => {
    console.log('PAGE ERROR:', error.message);
  });

  await page.goto('file:///' + __dirname.replace(/\\/g, '/') + '/index.html');
  
  await page.evaluate(() => {
      localStorage.setItem('active_operator_session_token', 'Krithika D.V');
      localStorage.setItem('active_operator_role', 'customer');
  });

  // Reload to apply localStorage
  await page.reload({ waitUntil: 'networkidle0' });
  await new Promise(r => setTimeout(r, 5000));
  
  await browser.close();
})();
