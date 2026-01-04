# Mega Coder

An AI-powered coding assistant that helps you develop Python programs, fix GitHub repositories, and get real-time coding tips by analyzing your screen.

## Features

- **Develop Python Programs**: Describe what you want, and Mega Coder will generate, test, and optimize Python code for you
- **Fix GitHub Repositories**: Provide a repository URL and describe changes you want - Mega Coder will analyze and implement them
- **Real-time Coding Tips**: Get live suggestions as you code by letting Mega Coder analyze your screen using OCR

## Requirements

- Python 3.10 or higher (required for Google Gemini API)
- Git
- [gitingest](https://github.com/cyclotruc/gitingest) CLI tool
- pylint

## Installation

1. **Clone or download this repository**

2. **Install all dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### Setting up the `.env` file

Mega Coder requires API keys for Google Gemini and OpenAI. Create a `.env` file in the same directory as `mega_coder.py`:

1. **Create the file**:
   ```bash
   touch .env
   ```

2. **Add your API keys** (open `.env` in a text editor and add):
   ```
   GOOGLE_API_KEY=your_google_gemini_api_key_here
   OPENAI_API_KEY=your_openai_api_key_here
   ```

3. **Get your API keys**:
   - **Google Gemini API**: Visit [Google AI Studio](https://makersuite.google.com/app/apikey) to get your API key
   - **OpenAI API**: Visit [OpenAI Platform](https://platform.openai.com/api-keys) to create an API key

⚠️ **Important**: Never commit your `.env` file to version control. Add it to your `.gitignore`:
```bash
echo ".env" >> .gitignore
```



## Usage

Run the program:
```bash
python mega_coder.py
```

### Main Menu Options

**1. Develop a Python Program**
- Describe the program you want to create
- Mega Coder generates code with input validation and test assertions
- Automatically fixes errors (up to 5 attempts)
- Optimizes code efficiency
- Runs pylint to ensure code quality

**2. Fix/Change Something in a GitHub Repository**
- Provide a public GitHub repository URL
- Describe what you want to fix, change, or explain
- Mega Coder analyzes the entire repository and provides the requested output

**3. Look at My Screen and Give Me Real-time Coding Tips**
- Mega Coder uses OCR to read code from your screen
- Provides suggestions for improvement when code is detected
- Press `Ctrl+C` to stop monitoring

**4. Exit**
- Quit the program

## Features in Detail

### Code Generation
- Generates complete, executable Python code
- Includes input validation for robustness
- Adds assert statements for automatic testing
- Handles edge cases appropriately

### Error Fixing
- Automatically detects and fixes runtime errors
- Makes up to 5 attempts to resolve issues
- Shows progress with a visual progress bar

### Code Optimization
- Improves code efficiency while maintaining functionality
- Measures and reports performance improvements
- Preserves all test assertions

### Code Linting
- Runs pylint to check code quality
- Automatically fixes lint warnings and errors
- Makes up to 3 attempts to achieve clean code
- Reports final code quality status

### Repository Analysis
- Uses gitingest to download and analyze repositories
- Powered by Gemini 2.5 Pro for complex code understanding
- Provides actionable fixes and explanations

### Real-time Tips
- Uses OCR to read code from your screen
- Detects code by looking for common keywords
- Cleans OCR errors and provides improvement suggestions
- Analyzes code structure, performance, and style

## Troubleshooting

- **API Key Errors**: Ensure your `.env` file is in the same directory as `mega_coder.py` and contains valid API keys
- **OCR Issues**: Ensure your screen has sufficient contrast and readable code
- **Repository Ingest Fails**: Verify the GitHub URL is correct and the repository is public

## Notes

- The program includes a random code corruption feature for testing (50% chance)
- Generated programs are saved as `program_output.py`
- Real-time tips require code keywords to be visible on screen
- Repository analysis requires public GitHub repositories
