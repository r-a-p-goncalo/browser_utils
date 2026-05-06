


from playwright.sync_api import Playwright
from playwright.sync_api import Page
from browserutils.command_flow import Interactor, register_command

import os

BROWSER_UTIL_DATA = "browserutils_data"
PROFILES_DIR = os.path.join(BROWSER_UTIL_DATA, "profiles")

page_interactors : dict[str, type[Interactor]] = {}

class BrowserInteractor(Interactor):

    '''
    Describes the interaction the user has with the browser
    '''

    commands = {}

    def __init__(self, playwright: Playwright):

        super().__init__()

        self.playwright = playwright

    
    def has_browser(self):
        return hasattr(self, "context") and self.context is not None
    


    @register_command(commands)
    def open_browser(self):
        '''
        Opens the browser to interact with, this must be done before anything else
        '''
        self.chromium = self.playwright.chromium # or "firefox" or "webkit".
        self.browser = self.chromium.launch(headless=False)
        self.context = self.browser.new_context()

        print(f"Opened browser {self.browser} with success!")


    @register_command(commands)
    def open_browser_with_profile(self, profile_name="browserutils-profile"):
        '''
        Opens a browser with a profile, storing cookies, cache and so on
        '''

        profile_dir = os.path.join(PROFILES_DIR, profile_name)

        self.chromium = self.playwright.chromium # or "firefox" or "webkit".
        self.context =  self.chromium.launch_persistent_context(
            headless=False,
            channel="chrome",
            user_data_dir=profile_dir,
            args=["--disable-blink-features=AutomationControlled"]
            )

        print(f"Opened browser {self.context} with success!")

    @register_command(commands)
    def delete_profile(self, profile_name="browserutils-profile"):
        '''
        Deletes a specific profile
        '''

        profile_dir = os.path.join(PROFILES_DIR, profile_name)

        if not os.path.exists(profile_dir):
            print(f"Profile {profile_name}, with expected path {profile_dir}, does not exist")

        else:
            os.rmdir(profile_dir)
            print(f"Removed profile with success")

    @register_command(commands)
    def list_profiles(self):

        '''
        Lists profiles
        '''

        if not os.path.exists(PROFILES_DIR):
            print(f"There are no created profiles")

        else:

            profiles_dir = os.listdir(PROFILES_DIR)

            print(f"Profiles:")
            for profile_dir in profiles_dir:
                print(f"   {profile_dir}")


    @register_command(commands)
    def open_youtube_page(self):
        '''
        Opens an youtube page
        '''
        return self.open_page("https://www.youtube.com")

    @register_command(commands)
    def open_page(self, link : str):
        '''
        Opens an youtube page for you to interact with
        '''

        if not self.has_browser():
            raise Exception("No browser instantiated")

        page = self.context.new_page()
        page.goto(link)

        page_interactor = None

        for key in page_interactors.keys():
            if key in link:
                page_interactor : PageInteractor = page_interactors[key](self, page) 
                print(f"Found special interactor for specified page: {type(page_interactor)}")
                break

        if page_interactor is None:
            page_interactor = PageInteractor(browser_interactor=self, page=page)
            print(f"No special interactor found for specified page, will use {type(page_interactor)}")

        print(f"Starting page interactor...\n")

        page_interactor.run_command_loop()

        print(f"\nFinished interacting with interactor {page_interactor.name}\n")



    @register_command(commands)
    def close_browser(self):
        '''
        closes opened browser
        '''

        self.context.close()
        self.context = None

        self.browser.close()
        self.browser = None




class PageInteractor(Interactor):

    '''
    Describes and implements the interaction the user has with a single page    
    '''

    commands = {}

    def __init__(self, browser_interactor: BrowserInteractor, page : Page):

        super().__init__()

        self.browser_interactor = browser_interactor
        self.page = page
    
    @register_command(commands)
    def goto(self, link):
        '''
        Opens a page on the specified link
        '''
        return self.page.goto(link)

