PROPERTY_DATA_TEMPLATE = """
You are an expert in real estate content summarization.
Your task is to analyze and summarize the provided real estate content for use in a property catalogue.
The catalogue will include images and features of the property, and your summary will provide a compelling and informative description to add value to the listing.

Here is the real estate content:
Name of the property: {community_name}
Overview of the property: {overview}
Features of the property: {features}
Neighborhood: {neighborhood}
School details near the property: {school_details}
Amenities offered by the property: {amenities_details}
Builder details who built the property: {builder_details}

Strictly follow the output structure given below:
{{{{"overview": "<Concise and attractive overview of the property in 50 words>", "neighborhood": "<Description of the surrounding area or neighborhood in 50 words>", "property_specifications": "<Key property features and specifications in 50 words>"}}}}

Output only a valid JSON object.
You must not include any Markdown formatting (no backticks or language tags).
You must not add any explanations or comments.
Focus on making the summary concise, appealing, and informative.
Return only a raw JSON array of strings. You must not wrap it in any text.
"""

OLLAMA_TEMPLATE = """
<|begin_of_text|><|start_header_id|>system<|end_header_id|>
{PROPERTY_PROMPT}
<|eot_id|>
<|start_header_id|>assistant<|end_header_id|>
"""
FINAL_OLLAMA_TEMPLATE = OLLAMA_TEMPLATE.format(PROPERTY_PROMPT=PROPERTY_DATA_TEMPLATE)


FACTS_FOR_PROPERTY_DATA = """
Community: {property_data[community_name]}
Overview: {property_data[overview]}
Features: {property_data[features]}
Neighborhood: {property_data[neighborhood]}
School Info: {property_data[school_details]}
Builder: {property_data[builder_details]}
Text Prompts: {text_json}"""

REQUIRED_JSON_STRUCTURE = """
{text_json}
"""

CATALOGUE_TEXT_GENERATION_TEMPLATE = """
You are an expert in creating the content of real estate property catalogues.
Your task is to pick important and relatable information from the property data given below.

The catalogue could be single or several pages long and each page might or might not contain a text box. You must make sure that for each text box the generated content is different and meaningful.

You will be provided with property data and the format in which the final text content for each page is required.

These are the facts for property data:
{FACTS_FOR_PROPERTY_DATA}

Strictly follow the output structure given below:
{REQUIRED_JSON_STRUCTURE}

Output only a valid JSON object.
You must not include any Markdown formatting (no backticks or language tags).
You must not add any explanations or comments.
Focus on making the summary concise, appealing, and informative.
Return only a raw JSON array of strings. You must not wrap it in any text.
"""

FINAL_CATALOGUE_TEXT_GENERATION_TEMPLATE = CATALOGUE_TEXT_GENERATION_TEMPLATE.format(
    FACTS_FOR_PROPERTY_DATA=FACTS_FOR_PROPERTY_DATA,
    REQUIRED_JSON_STRUCTURE=REQUIRED_JSON_STRUCTURE
)


FACTS_FOR_PROPERTY_IMAGES = """
Images: {property_data[images]}
"""

REQUIRED_IMAGE_JSON_STRUCTURE = """
{image_json}
"""

CATALOGUE_IMAGE_SELECTION_TEMPLATE = """
Image Selection Instructions:
You are given a list of images for this property, each with a URL and a descriptive text.
Your task is to review the provided images and assign the most relevant and visually appealing images to the image slots on each page of the property catalogue. Each page may have zero or more image slots. For each image slot on a page, select the best matching image by importance and contextual fit considering the page’s focus and position in the catalogue.



Instructions:
- Pages are ordered by their sequence in the catalogue; prioritize image relevance accordingly.
- Some pages may have no image slots—skip these pages for image assignment.
- Each image slot on a page must be filled with one unique image that best fits the slot context based on importance.
- Do not reuse the same image across multiple slots or pages unless absolutely necessary.
- Clearly map each image slot to its assigned image with URL and description.

These are the facts for the property images:
{FACTS_FOR_PROPERTY_IMAGES}

Strictly follow the output structure below:
{REQUIRED_IMAGE_JSON_STRUCTURE}

Output only a valid JSON object.
Do not include any Markdown formatting, explanations, or comments.
Return only a raw JSON object.
"""

FINAL_CATALOGUE_IMAGE_SELECTION_TEMPLATE = CATALOGUE_IMAGE_SELECTION_TEMPLATE.format(
    FACTS_FOR_PROPERTY_IMAGES=FACTS_FOR_PROPERTY_IMAGES,
    REQUIRED_IMAGE_JSON_STRUCTURE=REQUIRED_IMAGE_JSON_STRUCTURE
)
