import os
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()


class DocumentDatabase:

    def __init__(self, persist_directory="./chroma_db"):
        self.embeddings = OpenAIEmbeddings()
        self.persist_directory = persist_directory
        self.vectorstore = None
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

    def load_pdf(self, file_path: str, doc_type: str = "document"):
        """Загружает PDF и добавляет в базу"""
        loader = PyPDFLoader(file_path)
        documents = loader.load()

        for doc in documents:
            doc.metadata["type"] = doc_type
            doc.metadata["source"] = os.path.basename(file_path)

        chunks = self.splitter.split_documents(documents)

        if self.vectorstore is None:
            self.vectorstore = Chroma.from_documents(
                chunks,
                self.embeddings,
                persist_directory=self.persist_directory
            )
        else:
            self.vectorstore.add_documents(chunks)

        print(f"✅ Загружен: {file_path} ({len(chunks)} чанков)")
        return len(chunks)

    def load_text(self, text: str, doc_type: str = "vacancy", source: str = "manual"):
        """Загружает текст напрямую"""
        from langchain.schema import Document
        doc = Document(page_content=text, metadata={"type": doc_type, "source": source})
        chunks = self.splitter.split_documents([doc])

        if self.vectorstore is None:
            self.vectorstore = Chroma.from_documents(
                chunks,
                self.embeddings,
                persist_directory=self.persist_directory
            )
        else:
            self.vectorstore.add_documents(chunks)

        return len(chunks)

    def search(self, query: str, k: int = 4, filter_type: str = None):
        """Поиск по базе"""
        if self.vectorstore is None:
            return []

        if filter_type:
            results = self.vectorstore.similarity_search(
                query, k=k, filter={"type": filter_type}
            )
        else:
            results = self.vectorstore.similarity_search(query, k=k)

        return results

    def load_existing(self):
        """Загружает существующую базу"""
        if os.path.exists(self.persist_directory):
            self.vectorstore = Chroma(
                persist_directory=self.persist_directory,
                embedding_function=self.embeddings
            )
            print("✅ База загружена")
            return True
        return False
