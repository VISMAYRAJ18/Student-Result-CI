import pytest
from result import calculate_result

def test_student_pass():
    r = calculate_result([80, 70, 90])
    assert r["total"] == 240
    assert r["average"] == 80
    assert r["status"] == "Pass"

def test_student_fail():
    r = calculate_result([80, 35, 90])
    assert r["total"] == 205
    assert r["average"] == pytest.approx(68.333333)
    assert r["status"] == "Fail"

def test_zero_marks():
    r = calculate_result([0, 0, 0])
    assert r["total"] == 0
    assert r["average"] == 0
    assert r["status"] == "Fail"

def test_invalid_number_of_subjects():
    with pytest.raises(ValueError):
        calculate_result([80, 70])

def test_invalid_marks():
    with pytest.raises(ValueError):
        calculate_result([80, 120, 90])