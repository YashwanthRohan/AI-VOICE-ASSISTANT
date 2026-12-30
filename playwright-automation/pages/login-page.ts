import {Page, Locator} from '@playwright/test';
export class LoginPage{
    readonly page:Page;
    readonly username:Locator;
    readonly password:Locator;
    readonly loginButton:Locator;
    constructor(page:Page){
        this.page=page;
        this.username=page.locator('input[name="username"]');
        this.password=page.locator('input[name="password"]');
        this.loginButton=page.locator('button[type="submit"]');
    }
    async navigate(){
        await this.page.goto('/');
    }
    async login(username:string,password:string){
        await this.username.fill(username);
        await this.password.fill(password);
        await this.loginButton.click();
    }

    async getErrorMessage():Promise<string|null>{
        const message = await this.page.getByText('Invalid credentials').textContent();
        return message;
    }
}