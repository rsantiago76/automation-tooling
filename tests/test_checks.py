from autotool.checks import env_check

def test_env_check_missing():
    r = env_check("SOME_VAR_THAT_SHOULD_NOT_EXIST_123")
    assert r.passed is False
