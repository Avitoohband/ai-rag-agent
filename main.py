from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

model  = OllamaLLM(model="llama3.2")

template = """
You are an expert in answering questions based on the reviews of a restaurant
Here are the reviews : {reviews}
Here is the quiestion to asnwer : {question}
"""

prompt= ChatPromptTemplate.from_template(template)
chain = prompt | model

while True:
    print ("-" * 80)
    question = input ("Ask me a question about Pizza restaurant: ")
    print ("\n\n")
    if(question.lower() == "q"):
        print ("Goodbye...")
        break
    
    reviews = retriever.invoke(question)
    result = chain.invoke({"reviews": reviews, "question": question})
    print (result)    
    print ("-" * 80)






