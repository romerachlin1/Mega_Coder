from dotenv import load_dotenv
from google import genai
import os
import subprocess
import sys
import random
import time
from colorama import init as colorama_init, Fore
from openai import OpenAI
from tqdm import tqdm
import mss
from rapidocr_openvino import RapidOCR
import numpy as np

class MegaCoder:
    def __init__(self):
        load_dotenv()
        self.gen_ai_client = genai.Client()
        self.openai_client = OpenAI()
        self.running_time = 0
        try:
            colorama_init(autoreset=True)
        except Exception:
            pass

    def main_menu(self):
        self.clear_screen()
        print(Fore.CYAN + "\nI’m Mega Coder. What would you like me to do today?")
        print(Fore.CYAN + "1. Develop a python program.")
        print(Fore.CYAN + "2. Fix/change something in a Github repository.")
        print(Fore.CYAN + "3. Look at my screen and give me realtime coding tips.")
        print(Fore.CYAN + "4. Exit")
        user_choice = input(Fore.YELLOW + "\nEnter the number of your choice: ")
        if user_choice == '1':
            self.develop_python_program()
        elif user_choice == '2':
            self.fix_github_repo()
        elif user_choice == '3':
            self.realtime_coding_tips()
        elif user_choice == '4':
            print(Fore.CYAN + "Goodbye!")
            sys.exit(0)
        else:
            print(Fore.RED + "Invalid choice. Please try again.")
            self.main_menu()

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def develop_python_program(self):
        tqdm.write(Fore.CYAN + "\nDescribe the python program you want me to develop:")
        program_description = input()
        generated_code_result = self.generate_and_execute_code(program_description, "program_output.py")
        
        count_errors = 0
        with tqdm(total=5, desc="Fix attempts", unit="try", ncols=60) as pbar:
            while generated_code_result.returncode != 0 and count_errors < 5:
                generated_code_result = self.fix_error_in_code("program_output.py")
                count_errors += 1
                pbar.update(1)
            if generated_code_result.returncode == 0:
                pbar.n = pbar.total
                pbar.refresh()

        if generated_code_result.returncode != 0:
            tqdm.write(Fore.RED + "Sorry master, I have failed you. I can't create this program without issues.")
        else:
            tqdm.write(Fore.GREEN + "The program was created and executed successfully!")
            self.improve_code_efficiency("program_output.py")
            self.lint_code("program_output.py")

        self.return_to_main_menu()

    def generate_and_execute_code(self, i_prompt, i_fileName):
            generated_code = self.gen_ai_client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=f"""
{i_prompt}
    
Instructions for generating the Python code:
1. Only respond with the Python code itself. Do NOT include any explanations, comments, or Markdown formatting.
2. Do NOT wrap the code in ```python``` or any other code fences.
3. Make sure the code is executable and complete.
4. Include input validation: 
   - If the program asks for a number, check for empty input, non-integer input, and negative values if applicable.
   - If the program asks for a string, check for empty input.
   - Handle invalid input gracefully with user-friendly messages and re-prompt until valid input is provided.
5. Add 'assert' statements that automatically test the main logic of the program.
   - The asserts should raise an exception if the logic is incorrect.
6. Include a `main()` function or main guard (`if __name__ == "__main__":`) so the code can run directly.
7. Ensure the code handles normal edge cases appropriately.
8. Do not include any extra text or output outside of the code.
""")
            final_code = self.maybe_corrupt_code(generated_code.text)
            with open(i_fileName, "w") as file:
                file.write(final_code)

            print("\nExecuting the generated code...\n")
            start = time.perf_counter()
            code_execution_result = subprocess.run(
            ["python", i_fileName],
            stdin=sys.stdin,
            stdout=sys.stdout,
            stderr=sys.stderr
            )
            end = time.perf_counter()

            if self.running_time == 0 and code_execution_result.returncode == 0:
                self.running_time = end - start
                
            return code_execution_result
    
    def fix_error_in_code(self, i_fileName):
        with open(i_fileName, "r") as file:
            existing_code = file.read()
        tqdm.write(Fore.MAGENTA + "\nAttempting to fix errors reported in the generated code...")
        generated_code_response = self.generate_and_execute_code(
            "The following Python code has an error when executed. Please fix the error.\n\n" + existing_code, i_fileName)
        return generated_code_response

    def maybe_corrupt_code(self, i_code: str) -> str:
        # Randomly inject a small corruption into the code for testing purposes.
        return_code = i_code
        if random.random() < 0.5:
            return_code = "some random corruption" + i_code

        if return_code != i_code:
                tqdm.write(Fore.MAGENTA + "Injected random corruption into generated code for testing.")

        return return_code

    def improve_code_efficiency(self, i_fileName):
        tqdm.write(Fore.CYAN + "\nAttempting to improve code efficiency...")
        with open(i_fileName, "r") as file:
            existing_code = file.read()

        generated_code = self.gen_ai_client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=f"""
You are an AI code optimizer.
Improve the efficiency of the following Python code without changing its functionality.
Keep all asserts exactly as they are.
Do not include any explanations, text, comments, or markdown code blocks — output only the raw, executable Python code.

{existing_code}
""")
        with open(i_fileName, "w") as file:
            file.write(generated_code.text)

        start = time.perf_counter()
        subprocess.run(
        ["python", i_fileName],
        stdin=sys.stdin,
        stdout=sys.stdout,
        stderr=sys.stderr
        )
        end = time.perf_counter()

        current_running_time = end - start
        if self.running_time > current_running_time:
            tqdm.write(Fore.GREEN + f"\nCode running time optimized! It now runs in {current_running_time * 1000:.2f} milliseconds, while before it was {self.running_time * 1000:.2f} milliseconds")
            self.running_time = current_running_time

    def lint_code(self, i_fileName):
        tqdm.write(Fore.CYAN + "\nAttempting to lint the code...")
        count_errors = 0
        pylint_stdout_text = ""
        with tqdm(total=3, desc="Lint fixes", unit="try", ncols=60) as lint_pbar:
            while count_errors < 3:
                with open(i_fileName, "r") as file:
                    existing_code = file.read()
                count_errors += 1
                lint_process = subprocess.run(
                    ["pylint", i_fileName],
                    capture_output=True,
                    text=True
                )

                pylint_stdout_text = lint_process.stdout
                pylint_stderr_text = lint_process.stderr

                tqdm.write(Fore.MAGENTA + "PYLINT STDOUT:")
                print(pylint_stdout_text)
                tqdm.write(Fore.MAGENTA + "PYLINT STDERR:")
                print(pylint_stderr_text)
                
                if any(code in pylint_stdout_text for code in [": C", ": W", ": E", ": R", ": F"]):
                    tqdm.write(Fore.YELLOW + "\nThere are still lint errors / warnings.")
                else:
                    lint_pbar.n = lint_pbar.total
                    lint_pbar.refresh()
                    break

                generated_code_response = self.gen_ai_client.models.generate_content(
                    model="gemini-2.5-flash-lite",
                    contents=f"""
You are an expert Python AI developer. Your task is to improve the following Python code. 
Existing pylint analysis for this code is provided below:

--- PYLINT STDOUT ---
{pylint_stdout_text}

--- PYLINT STDERR ---
{pylint_stderr_text}

Your instructions:
1. Fix all lint warnings/errors.
2. Improve efficiency and style without changing functionality.
3. Keep all asserts exactly as they are.
4. Only respond with raw executable Python code — no explanations, comments, or markdown fences.
5. Do NOT wrap the code in ```python``` or any other code fences.

Here is the code to improve:

{existing_code}
"""
                )

                with open(i_fileName, "w") as file:
                    file.write(generated_code_response.text)
                lint_pbar.update(1)

            if not any(code in pylint_stdout_text for code in [": C", ": W", ": E", ": R", ": F"]):
                tqdm.write(Fore.GREEN + "\nAmazing. No lint errors / warnings.")
        
    def fix_github_repo(self):
        print(Fore.YELLOW + "\nGive me the full url of a public github repository:")
        repo_url = input()
        print(Fore.YELLOW + "\nDescribe what you want me to fix/change/explain in that repository:")
        change_description = input()

        try:
            git_ingest = subprocess.run(
                        ["gitingest", repo_url],
                        capture_output=True,
                        text=True
                    )
        except FileNotFoundError:
            print(Fore.RED + "\n'gitingest' tool not found. Please install it and ensure it's in your system PATH.")
            self.return_to_main_menu()
            return
        except Exception as e:
            print(Fore.RED + f"\nAn error occurred while trying to ingest the repository: {e}")
            self.fix_github_repo()
            return
            
        if git_ingest.returncode != 0:
            print(Fore.RED + "\nFailed to ingest the repository. Please check the URL and try again.")
            self.fix_github_repo()
            return
        
        print(Fore.CYAN + "\nRepository ingested successfully. Now processing your request...")
        git_ingest_stdout_text = git_ingest.stdout
        git_repo_query_response = self.gen_ai_client.models.generate_content(
            model="gemini-2.5-pro",
            contents=f"""
You are an expert senior software engineer and code reviewer. 
You will receive a user request followed by the full contents of a GitHub repository.

Your job:
- Understand the user’s instructions.
- Read and analyze the repository content.
- Make the requested changes, explanations, fixes, or improvements.
- Provide clear, actionable output.

IMPORTANT:
- Respond ONLY with the final result requested by the user.
- Do not include meta-commentary about the analysis process.

User request:
{change_description}

Repository contents:
{git_ingest_stdout_text}

Now produce the best possible answer to the user request.
""")
        print(Fore.GREEN + "\nHere is the result of your request:")
        print(git_repo_query_response.text)
        self.return_to_main_menu()

    def realtime_coding_tips(self):
        print(Fore.CYAN + "\nPerfect. Show me your screen and I will give you tips on how to improve the code I see.")
    
        prev_screen_text = ""
        code_keywords = ["def", "return", "if", "class", "import", "for", "while"]

        try:
            ocr = RapidOCR()
            with mss.mss() as screen_shot_tool:
                while True:
                    print(Fore.YELLOW + "\nPress Ctrl + C keys to stop recording and receiving tips.")
                    time.sleep(1)
                    
                    frame = np.array(screen_shot_tool.grab(screen_shot_tool.monitors[1]))
                    result, _ = ocr(frame)
                    cur_screen_text = "\n".join([line[1] for line in result])
                    
                    if any(word in cur_screen_text for word in code_keywords):
                        if cur_screen_text != prev_screen_text:
                            prev_screen_text = cur_screen_text
                            print(Fore.CYAN + "\nDetected code on screen. Analyzing for tips...")
                            print(Fore.RED + "\nDo not press any keys until I finish analyzing...")
                            code_tips_response = self.openai_client.responses.create(
                                model="gpt-5-mini",
                                input=f"""The following text was extracted from my screen using OCR. 
Please interpret it as code, clean any OCR mistakes, and explain how to improve it.
Ignore any non-code text.

Code:
{cur_screen_text}

Give me:
1. The cleaned, corrected version of the code.
2. A short explanation of what the code does.
3. Suggestions for improvement (clarity, performance, structure, or style).""")
                            print(Fore.GREEN + "\nHere are the tips based on the code I see:")
                            print(code_tips_response.output_text)
                            print(Fore.CYAN + "\nYou can continue coding or press Ctrl + C to stop receiving tips.")

        except KeyboardInterrupt:
            print(Fore.YELLOW + "\n\nStopping real-time analysis...")
            self.return_to_main_menu()

        
    def return_to_main_menu(self):
        input(Fore.CYAN + "\nPress Enter to return to the main menu...")
        self.main_menu()

def main():
    mega_coder = MegaCoder()
    mega_coder.main_menu()

if __name__ == "__main__":
    main()