from SecureWatch.log_analyzer import analyze_logs
import ipaddress

log_data = """2026-12-22 09:00:00 FAILED user1 192.168.1.10
2026-12-22 09:01:00 SUCCESS user2 192.168.1.20
2026-12-22 09:02:00 FAILED user3 192.168.1.30"""

def test_login_count(): #1
    
    result = analyze_logs(log_data)
    assert result["failedLogins"] == 2

def test_successful_login_count():  #2

    result = analyze_logs(log_data)
    assert result["successfulLogins"] == 1

def test_login_count_total():  #3

    result = analyze_logs(log_data)
    assert result["totalLogins"] == 3

def test_no_failed_logins():  #4

    log_data = "2026-12-22 09:01:00 SUCCESS user2 192.168.1.20"

    result = analyze_logs(log_data)
    assert result["failedLogins"] == 0

def test_empty_log_data():  #5

    result = analyze_logs("")

    assert result["totalLogins"] == 0
    assert result["failedLogins"] == 0
    assert result["successfulLogins"] == 0

def test_spaces():  #6

    result = analyze_logs("     ")
    assert result["totalLogins"] == 0

def test_invalid_log_line():  #7
    log_data = """2026-12-22 09:00:00 FAILED user1 192.168.1.10 
    INVALID LOG ENTRY 
    2026-12-22 09:01:00 SUCCESS user2 192.168.1.20"""

    result = analyze_logs(log_data)

    assert result["totalLogins"] == 2
    assert result["failedLogins"] == 1
    assert result["successfulLogins"] == 1

def test_success_after_multiple_failures(): #8
    log_data = """2026-12-22 09:00:00 FAILED user1 192.168.1.10
    2026-12-22 09:01:00 FAILED user1 192.168.1.10
    2026-12-22 09:02:00 FAILED user1 192.168.1.10
    2026-12-22 09:03:00 SUCCESS user1 192.168.1.10"""

    result = analyze_logs(log_data)

    assert result["successfulAfterFailures"][("192.168.1.10", "user1")] == 3

def test_invalid_ip_address(): #9
    log_data = """2026-12-22 09:00:00 FAILED user1 invalid_ip
    2026-12-22 09:01:00 SUCCESS user2 192.168.1.20"""

    result = analyze_logs(log_data)

    assert result["totalLogins"] == 1
    assert result["failedLogins"] == 0
    assert result["successfulLogins"] == 1


def test_brute_force_detection(): #10
    log_data = """  2026-12-22 09:00:00 FAILED user1 192.168.1.10
                    2026-12-22 09:01:00 FAILED user1 192.168.1.10
                    2026-12-22 09:02:00 FAILED user1 192.168.1.10
                    2026-12-22 09:03:00 FAILED user1 192.168.1.10
                    2026-12-22 09:04:00 FAILED user1 192.168.1.10
                    2026-12-22 09:06:00 FAILED user1 192.168.1.11
                    2026-12-22 10:01:00 FAILED user2 192.168.1.12
                    2026-12-22 12:02:00 FAILED user2 192.168.1.17
                    2026-12-22 13:03:00 FAILED user4 192.168.1.18
                    2026-12-22 14:04:00 FAILED user3 192.168.1.19
                    """

    result = analyze_logs(log_data)

    assert "192.168.1.10" in result["bruteForceIPs"]


def test_brute_force_only_four_attempts(): #11

    log_data = """2026-12-22 09:00:00 FAILED user1 192.168.1.10
2026-12-22 09:01:00 FAILED user1 192.168.1.10
2026-12-22 09:02:00 FAILED user1 192.168.1.10
2026-12-22 09:03:00 FAILED user1 192.168.1.10"""

    result = analyze_logs(log_data)

    assert "192.168.1.10" not in result["bruteForceIPs"]


def test_brute_force_unsorted_logs(): #12

    log_data = """2026-12-22 09:04:00 FAILED user1 192.168.1.10
2026-12-22 09:01:00 FAILED user1 192.168.1.10
2026-12-22 09:03:00 FAILED user1 192.168.1.10
2026-12-22 09:00:00 FAILED user1 192.168.1.10
2026-12-22 09:02:00 FAILED user1 192.168.1.10"""

    result = analyze_logs(log_data)

    assert "192.168.1.10" in result["bruteForceIPs"]