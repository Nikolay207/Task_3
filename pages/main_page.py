from pages.base_page import BasePage
from locators import main_locators
import allure
from urls import BASE_URL

class MainPage(BasePage):

    @allure.step('Открываем главную страницу')
    def open_main(self):
        self.go_to_url(BASE_URL)

    @allure.step('Кликаем по кнопке "Личный Кабинет"')
    def click_personal_account(self):
        self.wait_element_invisible(main_locators.MODAL_OVERLAY)
        self.click_js(main_locators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step('Кликаем по кнопке "Войти в аккаунт"')
    def click_login_account(self):
        self.wait_element_invisible(main_locators.MODAL_OVERLAY)
        self.click_js(main_locators.LOGIN_ACCOUNT_BUTTON)

    @allure.step('Проверяем, что пользователь авторизован')
    def is_user_logged_in(self):
        return self.check_element_is_displayed(main_locators.MAKE_ORDER_BUTTON)

    @allure.step('Кликаем по кнопке "Конструктор"')
    def click_constructor(self):
        self.click_js(main_locators.CONSTRUCTOR_BUTTON)

    @allure.step('Кликаем по кнопке "Лента Заказов"')
    def click_order_feed(self):
        self.click_js(main_locators.ORDER_FEED_BUTTON)

    @allure.step('Кликаем по первой карточке ингредиента')
    def click_first_ingredient(self):
        self.click_js(main_locators.FIRST_INGREDIENT_CARD)

    @allure.step('Закрываем модальное окно крестиком')
    def close_modal(self):
        self.click_js(main_locators.MODAL_CLOSE_BUTTON)

    @allure.step('Получаем значение счётчика первого ингредиента')
    def get_first_ingredient_counter(self):
        element = self.find_element_with_wait(main_locators.FIRST_INGREDIENT_COUNTER)
        return element.text

    @allure.step('Нажимаем кнопку «Оформить заказ»')
    def click_make_order(self):
        self.click_js(main_locators.MAKE_ORDER_BUTTON)

    @allure.step('Проверяем, что открылся конструктор')
    def is_constructor_opened(self):
        return self.check_element_is_displayed(main_locators.FIRST_INGREDIENT_CARD)

    @allure.step('Проверяем, что открылось окно с деталями ингредиента')
    def is_ingredient_modal_displayed(self):
        return self.check_element_is_displayed(main_locators.INGREDIENT_MODAL_TITLE)

    @allure.step('Проверяем, что окно с деталями ингредиента закрылось')
    def is_ingredient_modal_closed(self):
        return self.is_element_invisible(main_locators.INGREDIENT_MODAL_TITLE)

    @allure.step('Проверяем, что кнопка «Оформить заказ» доступна')
    def is_make_order_button_displayed(self):
        return self.check_element_is_displayed(main_locators.MAKE_ORDER_BUTTON)