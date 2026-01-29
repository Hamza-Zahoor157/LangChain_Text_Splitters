from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

with open("sample_code.py", "r") as file:
    code = file.read()

splitter = RecursiveCharacterTextSplitter.from_language(
    language= Language.PYTHON,
    chunk_size=1000,
    chunk_overlap=0
)

result = splitter.split_text(code)
print(len(result))
for i, chunk in enumerate(result):
    print(f"Chunk {i+1}:\n{chunk}\n")

