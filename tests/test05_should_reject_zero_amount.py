from tests.pages.transfer_page import TransferPage


def test_should_reject_zero_amount(driver, base_url):
    page = TransferPage(driver, base_url).open("/")

    page.select_rub_account()
    page.enter_card_number("5555444433332222")
    page.enter_amount("0")

    assert not page.is_transfer_button_present(), "Сумма 0 должна блокировать перевод (дефект)"