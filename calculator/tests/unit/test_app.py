import pytest
from app import calculate

def test_add():
    assert calculate(1, 2, "Add") == 3

def test_subtract():
    assert calculate(5, 3, "Subtract") == 2

def test_multiply():
    assert calculate(2, 4, "Multiply") == 8

def test_divide():
    assert calculate(8, 2, "Divide") == 4

def test_divide_by_zero():
    assert calculate(5, 0, "Divide") == "Error: Division by zero"
