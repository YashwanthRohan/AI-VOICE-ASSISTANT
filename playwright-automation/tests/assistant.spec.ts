import {test,expect} from '@playwright/test';
import {LoginPage} from '../pages/login-page';

// test('Empty Input Command',async({page})=>{
//     const loginPage = new LoginPage(page);
//     await loginPage.navigate();
//     await loginPage.login('username','password');
//     await expect(page.getByRole('heading',{name: 'Voice Assistant'})).toBeVisible();
//     await page.getByPlaceholder('Type your query here...').fill(" ");
//     await page.getByRole('button',{name:'Search'}).click();
//     await expect(page.locator('#desc')).toHaveText('Please enter a command.');

// });

// test('Command Request-Response Verification',async({page})=>{
//     const loginPage = new LoginPage(page);
//     await loginPage.navigate();
//     await loginPage.login('Rohan','Yash@123');
//     await expect(page.getByRole('heading',{name: 'Voice Assistant'})).toBeVisible();
//     await page.getByPlaceholder('Type your query here...').fill('play spotify');
//     const requestPromise = page.waitForRequest(request =>
//         request.url().includes('/command/') && request.method() === 'POST');
//     const responsePromise=page.waitForResponse(response=> 
//         response.url().includes('/command/'));
//     await page.getByRole('button',{name:'Search'}).click();
//     const request = await requestPromise;
//     const response=await responsePromise;

//     expect(request.method()).toBe('POST');
//     expect(request.url()).toContain('/command/');

//     expect(response.status()).toBe(200);
//     const body = await response.json();
//     expect(body.message).toBe('Opening Spotify...');
// });   

// test('Enter Key Submission',async({page})=>{
//     const loginPage=new LoginPage(page);
//     await loginPage.navigate();
//     await loginPage.login('Rohan','Yash@123');
//     await expect(page.getByRole('heading',{name:'Voice Assistant'})).toBeVisible();
//     await page.getByPlaceholder('Type your query here...').fill('Play Music');
//     const requestPromise=page.waitForRequest(request=> 
//         request.url().includes('/command/')&& request.method()==='POST');
//     const responsePromise=page.waitForResponse(response=>response.url().includes('/command/'));
//     await page.locator('id=search-btn').press('Enter');
//     const request=await requestPromise;
//     const response=await responsePromise;
//     expect(request.method()).toBe('POST');
//     expect(request.url()).toContain('/command/');
//     expect(response.status()).toBe(200);
//     expect((await response.json()).message).toBe('Opening Spotify...');
// });

// test('Negative Command Enter Key Submission',async({page})=>{
//     const loginPage=new LoginPage(page);
//     await loginPage.navigate();
//     await loginPage.login('Rohan','Yash@123');
//     await expect(page.getByRole('heading',{name:'Voice Assistant'})).toBeVisible();
//     await page.getByPlaceholder('Type your query here...').fill('I want to buy some goods');
//     const requestPromise=page.waitForRequest(request=> 
//         request.url().includes('/command/')&& request.method()==='POST');
//     const responsePromise=page.waitForResponse(response=>response.url().includes('/command/'));
//     await page.getByRole('button',{name:'Search'}).click();
//     const request=await requestPromise;
//     const response=await responsePromise;
//     expect(request.method()).toBe('POST');
//     expect(request.url()).toContain('/command/');
//     expect(response.status()).toBe(200);
//     expect((await response.json()).message).toBe('Command not recognized.');
//     await expect(page.locator('#desc')).toHaveText('Command not recognized.');
// });

test('Multiple requests',async({page})=>{
    const loginPage=new LoginPage(page);
    await loginPage.navigate();
    await loginPage.login('Rohan','Yash@123');
    await expect(page.getByRole('heading',{name:"Voice Assistant"})).toBeVisible();
    await page.getByPlaceholder('Type your query here...').fill('I want to listen to music');
    const firstrequestPromise=page.waitForRequest(request=> 
        request.url().includes('/command/')&& request.method()==='POST');
    const firstresponsePromise = page.waitForResponse(response =>
        response.url().includes('/command/') && response.request().method() === 'POST');    
    await page.getByRole('button',{name:"Search"}).click();
    console.log(page.url());
    const firstrequest=await firstrequestPromise;
    const firstresponse=await firstresponsePromise;
    expect(firstrequest.method()).toBe('POST');
    expect(firstrequest.url()).toContain('/command/');
    expect(firstresponse.status()).toBe(200);
    await expect(page.locator('#desc')).toHaveText('Opening Spotify...');

    await page.getByPlaceholder('Type your query here...').fill('I want to post some pics');
    const secondrequestPromise=page.waitForRequest(request=> 
      request.url().includes('/command/')&& request.method()==='POST');
    const secondresponsePromise=page.waitForResponse(response=>
        response.url().includes('/command/') && response.request().method()==='POST');
    await page.getByRole('button',{name:"Search"}).click();
    const secondrequest=await secondrequestPromise;
    const secondresponse=await secondresponsePromise;
    expect(secondrequest.method()).toBe('POST');
    expect(secondrequest.url()).toContain('/command/');
    expect(secondresponse.status()).toBe(200);
    await expect(page.locator('#desc')).toHaveText('Opening Instagram...');

});