import os
import re
import requests
from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load environment variables from .env file
load_dotenv()


# Load your API key from environment variable
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("Please set the GOOGLE_API_KEY environment variable with your valid API key.")


# Initialize Gemini client with API key
client = genai.Client(api_key="AIzaSyB_XdeJCjl90aDrJrb7hxjK4RlaRsGLkhs")


def classify_real_estate_image_url(image_url):
    """
    Download image from URL and send to Gemini 2.5 Flash model.
    Returns raw text including label and confidence.
    """
    # Download image bytes
    response = requests.get(image_url)
    response.raise_for_status()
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


    return result.text


import re

def parse_classification_output(output_text):
    """
    Parse label and confidence from output like:
    This image is classified as an **Entryway**.
    Confidence Score: **5/5**

    Converts confidence score out of 5 to percentage.
    """
    label_match = re.search(r'classified as an? \*\*(.+?)\*\*\.?', output_text, re.IGNORECASE)
    confidence_match = re.search(r'Confidence Score: \*\*(\d+(?:\.\d+)?)/(\d+)\*\*', output_text, re.IGNORECASE)

    label = label_match.group(1).strip() if label_match else None
    confidence = None

    if confidence_match:
        score = float(confidence_match.group(1))
        max_score = float(confidence_match.group(2))
        confidence = (score / max_score) * 100  # convert to percentage

    return label, confidence

def main():
    # Example image URL for testing
    image_url = "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033924-250311.jpg?maxWidth=1920"


    print(f"Classifying image: {image_url}")


    # Call classification function
    raw_output = classify_real_estate_image_url(image_url)
    print(f"Raw model output: {raw_output}")


    # Parse label and confidence
    label, confidence = parse_classification_output(raw_output)


    # Print results
    if label and confidence is not None:
        print(f"Image Category: {label}")
        print(f"Confidence Level: {confidence:.2f}%")
    else:
        print("Could not parse label and confidence from model output.")


if __name__ == "__main__":
    main()
