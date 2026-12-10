# The browser tab shows the app's icon instead of a blank page (it used to be a 404 in every demo check).


def test_page_links_the_tab_icon(client):
    html = client.get("/").get_data(as_text=True)
    assert '<link rel="icon" href="/static/favicon.ico">' in html


def test_tab_icon_is_served(client):
    resp = client.get("/static/favicon.ico")
    assert resp.status_code == 200
    assert resp.data[:4] == b"\x00\x00\x01\x00"  # an .ico file
