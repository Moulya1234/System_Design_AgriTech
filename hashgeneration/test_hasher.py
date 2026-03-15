import pytest
from hashingprog import generate_md5

def test_generate_md5_valid_string():
    assert generate_md5("hello") == "5d41402abc4b2a76b9719d911017c592"