from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

with open("sample_markdown.md", "r") as file:
    markdown_content = file.read()

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.MARKDOWN,
    chunk_size=500,
    chunk_overlap=0
)

result = splitter.split_text(markdown_content)
print(len(result))
for i, chunk in enumerate(result):
    print(f"Chunk {i+1}:\n{chunk}\n")