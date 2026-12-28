from don_cua_khach import insert_position, orders_of


def test_insert_position_returns_first_equal_position():
    keys = ["KH01", "KH03", "KH03", "KH03", "KH05", "KH07", "KH07"]
    assert insert_position(keys, "KH03") == 1


def test_insert_position_handles_boundaries_and_empty_list():
    keys = ["KH03", "KH05"]
    assert insert_position([], "KH03") == 0
    assert insert_position(keys, "KH01") == 0
    assert insert_position(keys, "KH99") == 2


def test_orders_of_returns_all_adjacent_orders():
    orders = [("KH01", "GH10021"), ("KH03", "GH10047"), ("KH03", "GH10052"),
              ("KH03", "GH10088"), ("KH05", "GH10113"), ("KH07", "GH10160"),
              ("KH07", "GH10194")]
    assert orders_of(orders, "KH03") == ["GH10047", "GH10052", "GH10088"]
    assert orders_of(orders, "KH07") == ["GH10160", "GH10194"]


def test_orders_of_returns_empty_for_missing_customer_and_empty_orders():
    orders = [("KH01", "GH10021"), ("KH03", "GH10047")]
    assert orders_of(orders, "KH02") == []
    assert orders_of(orders, "KH04") == []
    assert orders_of([], "KH01") == []
