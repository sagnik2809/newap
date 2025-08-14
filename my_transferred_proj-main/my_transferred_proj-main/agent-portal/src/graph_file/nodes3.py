from langchain_core.prompts import PromptTemplate
from langchain_google_genai import GoogleGenerativeAI
from src.graph_file.prompts import FINAL_CATALOGUE_TEXT_GENERATION_TEMPLATE, FINAL_OLLAMA_TEMPLATE
from src.graph_file.states import PropertyDataState
from langchain_core.output_parsers import JsonOutputParser
from langchain_ollama import OllamaLLM
from src.utils import extract_texttype_prompts
import faiss
import requests
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
import re


# Reference to faiss index (unused here but kept if needed)
faiss.IndexHNSW  


# Load environment variables from .env file
load_dotenv()


# Load API key
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY environment variable not set")


# Initialize Gemini Client with API key from .env
client = genai.Client(api_key=api_key)


def process_property_data(state: PropertyDataState):
    print("PROCESSING PROPERTY DATA.")
    llm = GoogleGenerativeAI(model="gemini-2.5-flash")
    state['text_json'] = extract_texttype_prompts(state['template_data'])
    prompt = PromptTemplate(template=FINAL_CATALOGUE_TEXT_GENERATION_TEMPLATE.format(**state))
    chain = prompt | llm | JsonOutputParser()

    response = chain.invoke(state)
    print("PROCESSED PROPERTY DATA IN GEMINI NODE.")
    return {"response": [response]}


def process_property_data_ollama(state: PropertyDataState):
    print("PROCESSING PROPERTY DATA.")
    llm = OllamaLLM(model="llama3.1:latest")
    prompt = PromptTemplate(template=FINAL_OLLAMA_TEMPLATE.format(**state))
    chain = prompt | llm | JsonOutputParser()

    response = chain.invoke(state)
    print("PROCESSED PROPERTY DATA IN OLLAMA NODE.")
    return {"response": [response]}


def classify_real_estate_image_url(image_url):
    """
    Download image from URL and send to Gemini 2.5 Flash model.
    Returns raw text including label and confidence.
    """
    try:
        # Download image bytes
        response = requests.get(image_url)
        response.raise_for_status()  # Raises HTTPError for bad requests
        image_bytes = response.content

        # Prepare image and prompt contents
        contents = [
            types.Part.from_bytes(data=image_bytes, mime_type='image/jpeg'),
            "Classify this real estate property image and provide the best label with confidence score."
        ]

        # Generate classification
        result = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents
        )

        print(f"Classification raw output for {image_url}:", result.text)  # Debug print to inspect output
        return result.text

    except Exception as e:
        print(f"Error classifying image {image_url}: {e}")
        return ""


import re

from langchain_core.prompts import PromptTemplate
from langchain_google_genai import GoogleGenerativeAI
from src.graph_file.prompts import FINAL_CATALOGUE_TEXT_GENERATION_TEMPLATE, FINAL_OLLAMA_TEMPLATE
from src.graph_file.states import PropertyDataState
from langchain_core.output_parsers import JsonOutputParser
from langchain_ollama import OllamaLLM
from src.utils import extract_texttype_prompts
import faiss
import requests
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
import re


# Reference to faiss index (unused here but kept if needed)
faiss.IndexHNSW  


# Load environment variables from .env file
load_dotenv()


# Load API key
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY environment variable not set")


# Initialize Gemini Client with API key from .env
client = genai.Client(api_key=api_key)


def process_property_data(state: PropertyDataState):
    print("PROCESSING PROPERTY DATA.")
    llm = GoogleGenerativeAI(model="gemini-2.5-flash")
    state['text_json'] = extract_texttype_prompts(state['template_data'])
    prompt = PromptTemplate(template=FINAL_CATALOGUE_TEXT_GENERATION_TEMPLATE.format(**state))
    chain = prompt | llm | JsonOutputParser()

    response = chain.invoke(state)
    print("PROCESSED PROPERTY DATA IN GEMINI NODE.")
    return {"response": [response]}


def process_property_data_ollama(state: PropertyDataState):
    print("PROCESSING PROPERTY DATA.")
    llm = OllamaLLM(model="llama3.1:latest")
    prompt = PromptTemplate(template=FINAL_OLLAMA_TEMPLATE.format(**state))
    chain = prompt | llm | JsonOutputParser()

    response = chain.invoke(state)
    print("PROCESSED PROPERTY DATA IN OLLAMA NODE.")
    return {"response": [response]}


import json
from google import genai
from google.genai import types
import requests


def classify_real_estate_image_url(image_url):
    """
    Download image from URL and send to Gemini 2.5 Flash model with strict JSON output prompt.
    The prompt instructs the model to return confidence as a decimal between 0 and 1.
    Returns raw model output text (expected to be JSON).
    """
    try:
        # Download image bytes
        response = requests.get(image_url)
        response.raise_for_status()
        image_bytes = response.content

        # Strict prompt to enforce JSON-only output with label and confidence (0 to 1)
        contents = [
            types.Part.from_bytes(data=image_bytes, mime_type='image/jpeg'),
            """You are a real estate image classifier.



Respond ONLY with a JSON object in the exact format below, with no additional text or formatting:

{
  "label": "<CategoryName>",
  "confidence": <ConfidenceScoreBetween0And1>
}

The confidence score should be a decimal number between 0 and 1.

Do NOT include markdown, explanations, or any other text."""
        ]

        result = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents
        )

        print(f"Classification raw output for {image_url}:", result.text)  # Debug logging
        return result.text

    except Exception as e:
        print(f"Error classifying image {image_url}: {e}")
        return ""


import time
import json

def classify_images_and_collect_results(image_urls, classify_func):
    """
    Given a list of image URLs and a classification function that
    returns JSON output with label and confidence (0-1),
    calls classify_func for each image,
    parses JSON, and returns a list of dicts with image_url, image_label, and confidence as float.
    Prints time taken for each classification after adding to results.
    """
    results = []

    for url in image_urls:
        start_time = time.time()

        classification_output = classify_func(url).strip()
        label, confidence = None, None

        try:
            parsed = json.loads(classification_output)
            label = parsed.get("label") or parsed.get("Label")
            confidence = parsed.get("confidence") or parsed.get("Confidence")

            # Confidence expected as float 0 to 1, ensure type float
            if confidence is not None:
                confidence = float(confidence)
                if confidence < 0 or confidence > 1:
                    print(f"Warning: Confidence {confidence} out of expected range (0 to 1).")
        except Exception as e:
            print(f"Warning: Failed to parse JSON for {url}: {e}")
            label = None
            confidence = None

        end_time = time.time()
        time_taken = end_time - start_time

        results.append({
            "image_url": url,
            "image_label": label,
            "confidence": confidence
        })

        # Print time taken after appending to results
        print(f"Processed URL {url} in {time_taken:.3f} seconds")

    print('Result is: ', results)
    return results
