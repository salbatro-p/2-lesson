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
test('deadline expires without scoring',async({page})=>{await page.clock.install();await page.goto('/');await expect(page.getByRole('heading',{name:'Yöntemi seç'})).toBeVisible();await page.clock.fastForward(21000);await expect(page.getByRole('status')).toContainText('Süre doldu');await expect(page.getByTestId('score')).toHaveText('0');await page.getByRole('button',{name:'Sonraki'}).click();await expect(page.getByTestId('timer')).toHaveText('20 s');});

test('complete ten questions and persist best score',async({page})=>{await page.goto('/');const response=await page.request.get('/data/bank_preview.json');const items=(await response.json()).filter((i:{mode_tags:string[]})=>i.mode_tags.includes('taktik'));for(let i=0;i<10;i++){await page.getByTestId('method-'+items[i].correct_method).click();await page.getByRole('button',{name:'Sonraki'}).click();}await expect(page.getByTestId('final-score')).toHaveText('10/10');await expect(page.getByTestId('best-score')).toHaveText('10');await page.reload();await expect(page.getByTestId('saved-best')).toHaveText('10');});
