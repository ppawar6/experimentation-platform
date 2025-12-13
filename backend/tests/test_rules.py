from app.rules import is_feature_enabled

def test_feature_disabled_by_default():
    flag = {"enabled": False}
    user = {"country": "US"}

    assert is_feature_enabled(flag, user) is False
