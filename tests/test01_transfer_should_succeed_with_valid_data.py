from tests.pages.transfer_page import TransferPage


def test_transfer_should_succeed_with_valid_data(driver, base_url):
    page = TransferPage(driver, base_url).open("/")

    page.select_rub_account()
    page.enter_card_number("5555444433332222")
    page.enter_amount("1500")
    page.submit_transfer()

    assert page.is_success_message_visible(), "Ожидается успешный перевод при корректных данных"