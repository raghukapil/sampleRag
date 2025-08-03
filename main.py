from chatbot import ChatBot

chatbot = ChatBot()

while True:
    question = input("Ask your question (q to quit): ");
    if question == "q":
        break
    result = chatbot.get_response(question)
    print(result)
