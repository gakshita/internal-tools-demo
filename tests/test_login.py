from tools.login import check_password


def test_check_password():
    assert check_password("ops", "hunter2")
    assert not check_password("ops", "wrong")
    assert not check_password("nobody", "hunter2")
