from app.LLM_Fix_Generator import LLMFixGenerator
from app.utils import HelperClass
from app.test_runner import TestRunner

from dotenv import load_dotenv
load_dotenv()

FILEPATH = "examples/bugging_calculator.py"

OUTPUT_FILEPATH = "examples/bugging_calculator.py"

def main():
    
    llm = LLMFixGenerator()
    helper = HelperClass()
    tester = TestRunner()

    code = helper.read_code(FILEPATH)

    for i in range(3):
        print(f"Attempt {i}")

        fixed_code = llm.get_fix(code)
        fixed_code = llm.clean_output(fixed_code)
        helper.write_code(OUTPUT_FILEPATH, fixed_code)

        if tester.run_tests():
            print("Fix successful")
            break
        else:
            print("Retrying")
            code = fixed_code

if __name__ == "__main__":
    main()