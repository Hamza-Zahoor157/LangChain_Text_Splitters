from langchain_text_splitters import RecursiveCharacterTextSplitter

with open("sample_document.txt", "r") as file:
    text = file.read()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=0
)

result = splitter.split_text(text)
print(len(result))

for i, chunk in enumerate(result):
    print(f"Chunk {i+1}:\n{chunk}\n")