from examples.bugging_calculator import Calculator

class TestCalculator:

    def setup_method(self):
        self.cal_obj = Calculator(5, 2)
    
    def test_add(self):
        assert self.cal_obj.add() == 7
    
    def test_subtract(self):
        assert self.cal_obj.subtract() == 3

    def test_multiply(self):
        assert self.cal_obj.multiply() == 10

    def test_divide(self):
        assert self.cal_obj.divide() == 2.5

    def test_power(self):
        assert self.cal_obj.power() == 25