const {test, expect} = require('@playwright/test');
const {AxeBuilder} = require('@axe-core/playwright');
test('home: layout and accessibility sample', async ({page}) => {
  const response = await page.goto('/');
  expect(response && response.ok()).toBeTruthy();
  await page.evaluate(() => document.fonts.ready);
  await expect(page.locator('h1')).toHaveCount(1);
  const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>document.documentElement.clientWidth+1);
  expect(overflow).toBeFalsy();
  const audit=await new AxeBuilder({page}).analyze();
  expect(audit.violations).toEqual([]);
});
test('home: visual candidate or approved baseline',async ({page})=>{
  await page.goto('/'); await page.evaluate(()=>document.fonts.ready);
  await expect(page).toHaveScreenshot('home.png',{animations:'disabled',fullPage:true});
});
