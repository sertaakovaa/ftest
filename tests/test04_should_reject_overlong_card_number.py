from tests.pages.transfer_page import TransferPage


def test_should_reject_overlong_card_number(driver, base_url):
    page = TransferPage(driver, base_url).open("/")

    page.select_rub_account()
    page.enter_card_number("55554444333322221111")  # > 16 цифр
    page.enter_amount("1000")

    assert not page.is_transfer_button_present(), "Карта длиннее 16 цифр должна блокироваться (дефект)"