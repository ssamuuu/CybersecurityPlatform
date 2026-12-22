from log_analyzer import analyze_logs

log_data = """2026-12-22 09:00:00 FAILED user1 192.168.1.10
2026-12-22 09:01:00 SUCCESS user2 192.168.1.20
2026-12-22 09:02:00 FAILED user3 192.168.1.30"""

def test_login_count():
    
    result = analyze_logs(log_data)
    assert result["failedLogins"] == 2

def test_successful_login_count():

    result = analyze_logs(log_data)
    assert result["successfulLogins"] == 1

def test_login_count_total():

    result = analyze_logs(log_data)
    assert result["totalLogins"] == 3

def test_no_failed_logins():

    result = analyze_logs(log_data)
    assert result["failedLogins"] == 0


def test_empty_log_data():

    result = analyze_logs("")
    
    assert result["totalLogins"] == 0
    assert result["failedLogins"] == 0
    assert result["successfulLogins"] == 0