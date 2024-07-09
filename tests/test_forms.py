import pytest
from selenium.common.exceptions import NoSuchElementException
from tests import conftest
from tests.BaseTest import BaseTest
from selenium.webdriver.common.by import By
from tests.conftest import setup_and_teardown


class TEST_FORMS(BaseTest): 

    @pytest.mark.usefixtures("setup_and_teardown")  
    def test_check_forms(self):
        browser = self.browser
        try:
            forms = browser.find_elements(By.ID,"resendFform")
            if forms:
                print(f"Found {len(forms)} form(s) on the page.")
                return True
            else:
                print("No forms found on the page.")
                return False
        except NoSuchElementException:
            print("No forms found on the page.")
            return False



   