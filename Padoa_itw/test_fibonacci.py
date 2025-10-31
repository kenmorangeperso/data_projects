import fibonacci
import pytest

# def test_fibonacci():
#    assert fibonacci.fibonacci(1) == 1
#    assert fibonacci.fibonacci(5) == 5

@pytest.mark.parametrize("value,result",
            [
                (1,1),
                (5,5),
                (8,21),
                (9,34)
            ]
            )
def test_fibonacci(value,result):
    assert fibonacci.fibonacci(value) == result
