import {test,expect} from '@playwright/test';
test('mobile practice, correct answer, next and Arabic',async({page})=>{
 await page.goto('/');
 const bank=await page.request.get('/data/bank_preview.json');
 const items=await bank.json();
 const q=items.find((i:{mode_tags:string[]})=>i.mode_tags.includes('taktik'));
 await expect(page.getByRole('heading',{name:'Yöntemi seç'})).toBeVisible();
 await page.getByTestId('method-'+q.correct_method).click();
 await expect(page.getByTestId('score')).toHaveText('1');
 await page.getByRole('button',{name:'Sonraki'}).click();
 await page.getByRole('button',{name:'AR',exact:true}).click();
 await expect(page.locator('main')).toHaveAttribute('dir','rtl');
 await expect(page.getByRole('heading',{name:'اختر الطريقة'})).toBeVisible();
 expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBeTruthy();
 await page.screenshot({path:'test-results/arena-ar.png',fullPage:true});
});