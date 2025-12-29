from calculator.calculator import Calculator 
 
class TestCalculator:     
    def test_divide(self):         
        # arrange         
        a = 4321         
        b = 1234 
        cal = Calculator() 
 
        # act 
        result = cal.divide(a, b) 
 
        # assert         
        expected = 3.5016207455429496
        assert result == expected 
