import {test,expect} from '@playwright/test';
test('has title',async({page})=>{
    await page.goto('https://the-internet.herokuapp.com/.');
    await expect(page).toHaveTitle('The Internet');
    await expect(page.getByRole('heading', { name: 'Welcome to the-internet' })).toBeVisible();
});