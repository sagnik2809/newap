from langchain_core.prompts import PromptTemplate
from langchain_google_genai import GoogleGenerativeAI
from src.graph_file.prompts import FINAL_CATALOGUE_TEXT_GENERATION_TEMPLATE, FINAL_OLLAMA_TEMPLATE
from src.graph_file.states import PropertyDataState
from langchain_core.output_parsers import JsonOutputParser
from langchain_ollama import OllamaLLM
from src.utils import extract_texttype_prompts
import faiss

faiss.IndexHNSW

def process_property_data(state: PropertyDataState):
    
    print("PROCESSING PROPERTY DATA.")
    llm = GoogleGenerativeAI(model="gemini-2.5-flash")
    state['text_json'] = extract_texttype_prompts(state['template_data'])
    prompt = PromptTemplate(template=FINAL_CATALOGUE_TEXT_GENERATION_TEMPLATE.format(**state))
    chain = prompt | llm | JsonOutputParser()

    response = chain.invoke(state)
    print("PROCESSED PROPERTY DATA IN GEMINI NODE.")
    return {"response":[response]}

def process_property_data_ollama(state: PropertyDataState):

    print("PROCESSING PROPERTY DATA.")
    llm = OllamaLLM(model="llama3.1:latest")
    prompt = PromptTemplate(template=FINAL_OLLAMA_TEMPLATE.format(**state))
    chain = prompt | llm | JsonOutputParser()
    
    response = chain.invoke(state)
    print("PROCESSED PROPERTY DATA IN OLLAMA NODE.")
    return {"response": [response]}