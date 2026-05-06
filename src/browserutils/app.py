
from playwright.sync_api import sync_playwright, Playwright
from collections.abc import Callable

from browserutils.commands.browser import BrowserInteractor
from browserutils.command_flow import run_command_loop





def start_browser_control():
    '''
    This is the main function
    '''

    with sync_playwright() as p:

        print(f"Initializing controller...")
        browser_interactor = BrowserInteractor(p)
        print(f"Initialized controller with success!\n")

        run_command_loop(browser_interactor)



    


