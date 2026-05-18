'''this checks if our math and rejection sampling logic actually respects the minimum and maximum boundaries
'''
import pytest
from qrng.core import generate_random_int

def test_generate_random_int_range():
    '''test that the number stays within the requested boundaries
    '''
    min_val, max_val = 5, 10

    # run it a few times to be sure
    for _ in range(5):
        result = generate_random_int(min_val, max_val)
        assert min_val <= result <= max_val

def test_generate_random_int():
    '''test that the program crashes safely if the user puts in bad numbers.
    '''
    with pytest.raises(ValueError):
        #min cannot be higher that max!
        generate_random_int(100,10)