import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.service import Service


# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException

    code = None

    for i in range(10):
        try:
            logs = [
                log["message"]
                for log in driver.get_log('performance')
                if log.get("message")
                and 'api/v1/number?number' in log.get("message")
            ]

            for log in reversed(logs):
                message_data = json.loads(log)["message"]

                body = driver.execute_cdp_cmd(
                    'Network.getResponseBody',
                    {'requestId': message_data["params"]["requestId"]}
                )

                code = ''.join(
                    [x for x in body['body'] if x.isdigit()]
                )

        except WebDriverException:
            time.sleep(1)
            continue

        if not code:
            raise Exception(
                "No se encontró el código de confirmación del teléfono.\n"
                "Utiliza 'retrieve_phone_code' solo después de haber solicitado "
                "el código de confirmación del teléfono."
            )

        return code


class UrbanRoutesPage:

    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')

    # PRIMER botón "Pedir un taxi"
    request_taxi_button = (
        By.XPATH,
        "//button[contains(., 'Pedir un taxi')]"
    )

    # SEGUNDO botón "Pedir un taxi"
    request_taxi_final_button = (
        By.CSS_SELECTOR,
        "button.smart-button"
    )

    comfort_tariff = (
        By.XPATH,
        "//div[contains(@class, 'tcard-title') and normalize-space()='Comfort']"
    )

    telephone_button = (
        By.XPATH,
        "//div[contains(@class, 'np-button')]"
    )

    telephone_number = (By.ID, "phone")

    next_button = (
        By.XPATH,
        "//button[@type='submit' and normalize-space()='Siguiente']"
    )

    sms_code = (
        By.CSS_SELECTOR,
        "div.section.active input#code.input"
    )

    confirm_sms_button = (
        By.XPATH,
        "//button[@type='submit' and normalize-space()='Confirmar']"
    )

    payment_method = (
        By.XPATH,
        "//div[contains(@class, 'pp-button') and .//div[normalize-space()='Método de pago']]"
    )

    add_card_option = (
        By.XPATH,
        "//div[contains(@class, 'pp-row') and .//div[normalize-space()='Agregar tarjeta']]"
    )

    card_number = (
        By.CSS_SELECTOR,
        "div.section.active.unusual input#number"
    )

    card_code = (
        By.CSS_SELECTOR,
        "div.section.active.unusual input#code.card-input"
    )

    # Botón "Agregar" de la tarjeta
    add_card_button = (
        By.XPATH,
        "//div[contains(@class, 'pp-buttons')]//button[@type='submit' and normalize-space()='Agregar']"
    )

    # Botón (X) para cerrar el modal "Método de pago"
    payment_method_close_button = (
        By.XPATH,
        "(//button[@class='close-button section-close'])[3]"
    )

    comment = (By.ID, "comment")

    blanket = (
        By.XPATH,
        "//div[contains(@class, 'r-sw-container')][.//div[contains(@class, 'r-sw-label') and normalize-space()='Manta y pañuelos']]//input[@type='checkbox']"
    )

    ice_cream_plus = (
        By.XPATH,
        "//div[@class='r-counter-label' and normalize-space()='Helado']/following-sibling::div[@class='r-counter']//div[contains(@class, 'counter-plus')]"
    )

    # Elemento dinámico del modal de búsqueda/conductor
    driver_info = (
        By.CSS_SELECTOR,
        "div.order-header-title"
    )

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.from_field
            )
        ).send_keys(from_address)

    def set_to(self, to_address):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.to_field
            )
        ).send_keys(to_address)

    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    def get_from(self):
        return self.driver.find_element(
            *self.from_field
        ).get_property('value')

    def get_to(self):
        return self.driver.find_element(
            *self.to_field
        ).get_property('value')

    def click_next(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.next_button
            )
        ).click()

    def set_sms_code(self, code):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.sms_code
            )
        ).send_keys(code)

    def confirm_sms_code(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.confirm_sms_button
            )
        ).click()

    # PRIMER "Pedir un taxi"
    def request_taxi(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.request_taxi_button
            )
        ).click()

    # SEGUNDO "Pedir un taxi"
    def request_taxi_final(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.request_taxi_final_button
            )
        ).click()

    def select_comfort(self):
        comfort = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.comfort_tariff
            )
        )

        comfort.click()

    def set_phone(self, telephone_number):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.telephone_button
            )
        ).click()

        phone = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.telephone_number
            )
        )

        phone.send_keys(telephone_number)

    def click_payment_method(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.payment_method
            )
        ).click()

    def click_add_card(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.add_card_option
            )
        ).click()

    def set_card_number(self, card_number):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.card_number
            )
        ).send_keys(card_number)

    def set_card_code(self, card_code):
        field = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.card_code
            )
        )

        field.send_keys(card_code)

        # Quitar el foco para activar el botón "Agregar"
        field.send_keys(Keys.TAB)

    def click_add_card_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.add_card_button
            )
        ).click()

    def close_payment_method(self):
        close_button = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.payment_method_close_button
            )
        )

        close_button.click()

        # Confirmar que el modal de pago desapareció
        WebDriverWait(self.driver, 10).until(
            expected_conditions.invisibility_of_element_located(
                self.payment_method_close_button
            )
        )

    def set_comment(self, comment):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.comment
            )
        ).send_keys(comment)

    def select_blanket(self):
        blanket = WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(
                self.blanket
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            blanket
        )

    def add_ice_cream(self):
        plus_button = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.ice_cream_plus
            )
        )

        # El contador empieza en 0
        # Hacemos 2 clics para solicitar 2 helados
        plus_button.click()
        plus_button.click()

    def wait_driver_info(self):
        WebDriverWait(self.driver, 60).until(
            expected_conditions.text_to_be_present_in_element(
                self.driver_info,
                "El conductor llegará"
            )
        )


class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        # no modificar
        options = webdriver.ChromeOptions()

        options.set_capability(
            "goog:loggingPrefs",
            {"performance": "ALL"}
        )

        service = Service(
            executable_path="chromedriver.exe"
        )

        cls.driver = webdriver.Chrome(
            service=service,
            options=options
        )

    def test_set_route(self):

        self.driver.get(data.urban_routes_url)

        routes_page = UrbanRoutesPage(self.driver)

        address_from = data.address_from
        address_to = data.address_to

        routes_page.set_route(
            address_from,
            address_to)

        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

        # ==========================================
        # PRIMER PEDIR UN TAXI
        # ==========================================

        routes_page.request_taxi()

        # ==========================================
        # TARIFA COMFORT
        # ==========================================

        routes_page.select_comfort()

        # ==========================================
        # NÚMERO DE TELÉFONO
        # ==========================================

        routes_page.set_phone(
            data.phone_number)

        # ==========================================
        # SIGUIENTE
        # ==========================================

        routes_page.click_next()

        # Esperar código SMS
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                routes_page.sms_code))

        # Obtener código de confirmación
        phone_code = retrieve_phone_code(
            self.driver)

        # Introducir código SMS
        routes_page.set_sms_code(
            phone_code)

        # Confirmar código SMS
        routes_page.confirm_sms_code()

        # ==========================================
        # MÉTODO DE PAGO
        # ==========================================

        routes_page.click_payment_method()

        # Agregar tarjeta
        routes_page.click_add_card()

        # Número de tarjeta
        routes_page.set_card_number(
            data.card_number)

        # Código/CVV
        routes_page.set_card_code(
            data.card_code)

        # Agregar tarjeta
        routes_page.click_add_card_button()

        # Cerrar modal "Método de pago" con X
        routes_page.close_payment_method()

        # ==========================================
        # MENSAJE PARA EL CONDUCTOR
        # ==========================================

        routes_page.set_comment(
            data.message_for_driver)

        # ==========================================
        # MANTA Y PAÑUELOS
        # ==========================================

        routes_page.select_blanket()

        # ==========================================
        # 2 HELADOS
        # ==========================================

        routes_page.add_ice_cream()

        # ==========================================
        # SEGUNDO / FINAL PEDIR UN TAXI
        # ==========================================

        routes_page.request_taxi_final()

        # ==========================================
        # ESPERAR INFORMACIÓN DEL CONDUCTOR
        # ==========================================

        routes_page.wait_driver_info()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()