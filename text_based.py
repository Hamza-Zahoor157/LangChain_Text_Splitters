from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

# with open("sample_document.txt", "r") as file:
#     text = file.read()

loader = PyPDFLoader("D:\\LangChain\\LangChain_Text_Splitters\\Lecture_11_Feature_Engineering.pdf")
documents = loader.load()

splitter = CharacterTextSplitter(separator="", chunk_size=500, chunk_overlap=0)

result = splitter.split_documents(documents)

print(result[32].page_content)  
print(f"Total chunks created: {len(result)}") 
print(f"Metadata of first chunk: {result[32].metadata}")  



