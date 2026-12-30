import {test,expect} from '@playwright/test';
import {LoginPage} from '../pages/login-page';
// test('Successful Login',async({page})=>{
//     const loginPage = new LoginPage(page);
//     await loginPage.navigate();
//     await loginPage.login('Rohan', 'Yash@123');
//     await expect(page.locator('body')).toContainText('Voice Assistant');
//     await loginPage.navigate();
    
// });

// test('Unsuccessful Login',async({page})=>{
//     const loginPage=new LoginPage(page);
//     await loginPage.navigate();
//     await loginPage.login('Rohan','yash@123');
//     const errorMessage = await loginPage.getErrorMessage();
//     await expect(errorMessage).toBe('Invalid credentials');
// });


// test('Empty required fields',async({page})=>{
//     const loginPage=new LoginPage(page);
//     await loginPage.navigate();
//     await loginPage.login("","");
//     await expect(loginPage.username).toHaveValue('');
//     await expect(loginPage.password).toHaveValue('');
//     await expect(loginPage.page.locator('input[name="username"]:invalid, input[name="password"]:invalid')).toHaveCount(2);
// });

test ('Home Page',async({page})=>{
    const loginPage=new LoginPage(page);
    await loginPage.navigate();
    await loginPage.login('Rohan','Yash@123');
    await expect(page.getByRole('heading',{name: 'Voice Assistant'})).toBeVisible();
    await expect(page.getByRole('button', { name: 'Start Listening' })).toBeVisible();
    await expect(page.getByRole('button', { name: 'Search' })).toBeVisible();
    await expect(page.getByPlaceholder('Type your query here...')).toBeVisible();
    await expect(page.getByText('Voice response will appear here...')).toBeVisible();
});