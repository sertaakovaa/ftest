from tests.pages.transfer_page import TransferPage


def test_should_show_insufficient_funds_message(driver, base_url):
    page = TransferPage(driver, base_url).open("/?balance=5000&reserved=0")

    page.select_rub_account()
    page.enter_card_number("5555444433332222")
    page.enter_amount("10000")

    assert page.is_insufficient_funds_visible(), "Должно отображаться сообщение о недостатке средств"
    assert not page.is_transfer_button_present(), "Кнопка перевода должна быть недоступна"