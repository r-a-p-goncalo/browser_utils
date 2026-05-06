


from browserutils.commands.browser import BrowserInteractor, PageInteractor, page_interactors
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from browserutils.command_flow import register_command


class YTPageInteractor(PageInteractor):

    commands = {}

    def __init__(self, browser_interactor: BrowserInteractor, page):

        super().__init__(browser_interactor, page)

    
    def _is_logged_in(self):

        try:
            self.page.locator("#avatar-btn").wait_for(state="visible", timeout=3000)
            return True
        except PlaywrightTimeoutError:
            return False
        
    @register_command(commands)
    def is_logged_in(self):

        '''
        Shows if the user is logged in its youtube account
        '''

        if self._is_logged_in():
            print(f"User is logged in in its youtube account")

        else:
            print(f"User is not logged in in its youtube account")


    @register_command(commands)
    def unsubscribe_channels(self):

        '''
        Unsubscribes from all channels of the user
        '''

        if not self._is_logged_in():
            raise Exception(f"User is not logged in in its youtube account, can't show subscriptions")
        
        self.goto("https://www.youtube.com/feed/channels")

        grid = self.page.locator("#grid-container")
        subscription_renderings = grid.locator("> *")

        number_of_subcriptions = subscription_renderings.count()

        print(f"Channels ({number_of_subcriptions}):")

        for i in range(number_of_subcriptions):

            # access the first displayed subscription
            subscription_rendering = subscription_renderings.nth(i)

            channel_title_rendering =  subscription_rendering.locator("#channel-title")
            text = channel_title_rendering.locator("#text")
            channel_name_str = str(text.inner_text())

            
            notification_button = subscription_rendering.locator("#notification-preference-button")
            notification_button.wait_for(state="visible", timeout=5000)
            notification_button.click()

            # Click the "Unsubscribe" option in the dropdown menu.
            unsubscribe_option = self.page.get_by_role("menuitem", name="Unsubscribe")
            unsubscribe_option.wait_for(state="visible", timeout=5000)
            unsubscribe_option.click()

            # Confirm in the "Are you sure?" dialog.
            confirm_unsubscribe_button = self.page.get_by_role("button", name="Unsubscribe")
            confirm_unsubscribe_button.wait_for(state="visible", timeout=5000)
            confirm_unsubscribe_button.click()


            print(f"    Unsubscribed from channel {channel_name_str}")

            self.page.wait_for_timeout(1000)
            
        print()


    @register_command(commands)
    def show_subscriptions_information(self):

        '''
        Shows the subcriptions of the account
        '''

        if not self._is_logged_in():
            raise Exception(f"User is not logged in in its youtube account, can't show subscriptions")
        
        self.goto("https://www.youtube.com/feed/channels")

        grid = self.page.locator("#grid-container")
        subscription_renderings = grid.locator("> *")

        number_of_subcriptions = subscription_renderings.count()

        print(f"Channels ({number_of_subcriptions}):")

        for i in range(number_of_subcriptions):

            subscription_rendering = subscription_renderings.nth(i)

            channel_title_rendering =  subscription_rendering.locator("#channel-title")
            text = channel_title_rendering.locator("#text")
            channel_name_str = str(text.inner_text())
            print(f"    {channel_name_str}")
            
        print()




page_interactors["youtube.com"] = YTPageInteractor