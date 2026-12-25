import {test,expect} from '@playwright/test';
import {LoginPage} from '../pages/login-page';
test('Successful Login',async({page})=>{
    const loginPage = new LoginPage(page);
    await loginPage.navigate();
    await loginPage.login('Rohan', 'Yash@123');
    await expect(page.locator('body')).toContainText('Voice Assistant');
    await loginPage.navigate();
    
});

test('Unsuccessful Login',async({page})=>{
    const loginPage=new LoginPage(page);
    await loginPage.navigate();
    await loginPage.login('Rohan','yash@123');
    await expect(page.locator('body')).toContainText('Invalid credentials');
});