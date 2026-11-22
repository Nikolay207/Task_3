from pages.base_page import BasePage
from locators import account_locators
from selenium.webdriver.support import expected_conditions
import allure

class AccountPage(BasePage):

    @allure.step('Переходим в историю заказов')
    def go_to_order_history(self):
        self.click_js(account_locators.ACCOUNT_HISTORY_BUTTON)

    @allure.step('Выходим из аккаунта')
    def logout(self):
        self.click_js(account_locators.LOGOUT_BUTTON)

    @allure.step('Получаем номер первого заказа из истории')
    def get_history_order_number(self):
        return self.get_text_from_element(account_locators.HISTORY_ORDER_NUMBER)

    @allure.step('Проверяем, что открылась страница личного кабинета')
    def is_account_page_opened(self):
        try:
            self.wait.until(expected_conditions.visibility_of_element_located(account_locators.LOGOUT_BUTTON))
            return True
        except Exception:
            return False