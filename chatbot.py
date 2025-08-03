from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from document_vector import retriever

class ChatBot:
    def __init__(self):

        self.modal = OllamaLLM(model="llama3.2:1b")
        
        self.templete = """ 
            You are an document reader.
            You should answer the user's question as best you can, based on the context provided. Keep your answers short and relevant.
            here are some context of the chatbot:
            {context}
            here is the user's question:
            {question}
            """
        
        self.prompt = ChatPromptTemplate.from_template(self.templete)
        self.chain = self.prompt | self.modal
    
    def get_response(self, question):
        context = retriever.invoke(question)
        return self.chain.invoke({"context": context, "question": question})