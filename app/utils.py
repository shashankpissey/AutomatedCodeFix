

class HelperClass:

    def __init__(self):
        pass

    def read_code(self, path):
        with open(path, "r") as f:
            return f.read()
        
    def write_code(self, path, code):
        with open(path, "w") as f:
            return f.write(code)
        
    