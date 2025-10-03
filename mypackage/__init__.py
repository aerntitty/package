from mypackage import myModule

def test_top_n():
    """Test the top_n function from myModule."""
    assert myModule.top_n([1, 3, 2, 5, 4], 3) == [5, 4, 3]
    assert myModule.top_n([10, 20, 30, 40, 50], 2) == [50, 40]
    assert myModule.top_n([5, 1, 3, 2, 4], 5) == [5, 4, 3, 2, 1]
    assert myModule.top_n([7, 8, 9], 1) == [9]
    assert myModule.top_n([1], 1) == [1]