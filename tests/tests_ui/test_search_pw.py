from playwright.sync_api import expect

from pages.products_pw import ProductPage


def test_search_blue_top(page, base_url):
    catalog = ProductPage(page, base_url)

    catalog.open()

    expect(catalog.title).to_have_text(
        "All Products",
        ignore_case=True
    )

    catalog.search("Blue Top")

    expect(catalog.title).to_have_text(
        "Searched Products",
        ignore_case=True
    )

    expect(catalog.names).to_have_text(["Blue Top"])
    expect(catalog.names).to_be_visible()

def test_search_no_products(page, base_url):
    catalog = ProductPage(page, base_url)

    catalog.open()

    expect(catalog.title).to_have_text(
        "All Products",
        ignore_case=True
    )

    catalog.search("qa_no_product_72941")

    expect(page).to_have_url(
        f"{base_url}/products?search=qa_no_product_72941"
    )

    expect(catalog.title).to_have_text(
        "Searched Products",
        ignore_case=True
    )

    expect(catalog.names).to_have_count(0)


def test_repeated_search(page, base_url):
    catalog = ProductPage(page, base_url)
    catalog.open()

    catalog.search("Blue Top")

    expect(page).to_have_url(
        f"{base_url}/products?search=Blue%20Top"
    )
    expect(catalog.title).to_have_text(
        "Searched Products", ignore_case=True
    )
    expect(catalog.names).to_have_text(["Blue Top"])

    catalog.search("Men Tshirt")

    expect(page).to_have_url(
        f"{base_url}/products?search=Men%20Tshirt"
    )
    expect(catalog.title).to_have_text(
        "Searched Products", ignore_case=True
    )
    expect(catalog.names).to_have_text(["Men Tshirt"])
