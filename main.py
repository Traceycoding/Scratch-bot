import asyncio
from playwright.async_api import async_playwright

async def run_registration_bot():
    async with async_playwright() as p:
        # 1. Launch browser (headless=False lets you watch the bot work)
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        # 2. Go to the website
        await page.goto("https://Scratch.mit.edu/join")

        # 3. Enter Credentials
        await page.locator("input[placeholder='Username']").fill("YOUR USERNAME")
        await page.locator("input[name='password']").fill("YOUR PASSWORD")
        await page.locator("text='Type password again'").click()
        await page.keyboard.type("Your_Password_Again")
        await page.get_by_role("button", name="Next").click()

        # 4. Location Selection
        await page.locator("text='Select country'").click()
        await page.get_by_role("option", name="YOUR COUNTRY").click()
        await page.locator("text='Select state'").click()
        await page.get_by_role("option", name="YOUR STATE").click()
        await page.get_by_role("button", name="Next").click()

        # 5. Birth Date & Gender
        await page.locator("text='Month'").click()
        await page.get_by_role("option", name="MONTH").click()
        await page.locator("text='Year'").click()
        await page.get_by_role("option", name="BIRTH YEAR").click()
        await page.get_by_role("button", name="Next").click()

        await page.get_by_role("button", name="YOUR GENDER").click() # Male or Female
        await page.get_by_role("button", name="Next").click()

        # 6. Terms & Finalizing
        await page.get_by_label("I confirm that I have read and agree").check()
        await page.locator("text='Email adress'").click()
        await page.keyboard.type("YOUR EMAIL")
        
        await page.get_by_role("button", name="Create Your Account").click()

        # 7. Wait for manual email confirmation or next step
        print("Registration complete. Check email for confirmation.")
        await asyncio.sleep(10) 
        await browser.close()

asyncio.run(run_registration_bot())
