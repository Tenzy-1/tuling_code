from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(r'财务管理文档.pdf')
print(loader)
print("-----"*25)
pages = loader.load()

# print(pages)

# print(pages[0].page_content) # 只输出第一部分

# for page in pages:
#     print(page)

for i in range(0,len(pages),1):
    print(pages[i].page_content)
