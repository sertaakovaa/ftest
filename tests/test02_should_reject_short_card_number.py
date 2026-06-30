from tests.pages.transfer_page import TransferPage


def test_should_reject_short_card_number(driver, base_url):
    page = TransferPage(driver, base_url).open("/")

    page.select_rub_account()
    page.enter_card_number("12345678")  # короткая карта
    page.enter_amount("1000")

    assert not page.is_transfer_button_present(), "Перевод не должен быть доступен при коротком номере карты"