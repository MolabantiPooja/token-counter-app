import tiktoken

# Choose a tokenizer (here we use cl100k_base, common for GPT-4/3.5)
enc = tiktoken.get_encoding("cl100k_base")

# Test inputs
short_text = "Hello world!"
long_paragraph = """Streamlit is an open-source app framework for Machine Learning and Data Science teams.
It helps you build beautiful web apps quickly, with minimal effort, and deploy them easily."""
code_snippet = """def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)"""

# Tokenize and count
print("Short text tokens:", len(enc.encode(short_text)))
print("Long paragraph tokens:", len(enc.encode(long_paragraph)))
print("Code snippet tokens:", len(enc.encode(code_snippet)))
