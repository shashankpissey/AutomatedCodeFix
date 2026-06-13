import ollama
import os
from dotenv import load_dotenv

load_dotenv()

class LLMFixGenerator():

    def __init__(self):
        pass

    def get_fix(self, code: str) -> str:
        prompt = f"""
        You are a Junior Python Developer \
        You are given a buggy code and asked to fix it.
        
        Your Job is:
        1. Fix the buggy code provided in the below within \
        the angular bracket
        2. Make a copy of the code passed to you in same folder \
        name it as buggy_code_backup.py
        3. Give the change comments and limit each comment to 5 tokens 
        4. Return ONLY raw Python code.

        <{code}>
        """

        response = ollama.chat(
            model="phi3",
            messages=[{"role": "user", "content": prompt}]
        )

        return response['message']['content']
    
    def clean_output(self, text):
        return text.replace("```python", "").replace("```", "").strip()