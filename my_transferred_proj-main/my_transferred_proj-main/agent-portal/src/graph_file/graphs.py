from langgraph.graph import StateGraph, START, END
from src.graph_file.states import PropertyDataState
from src.graph_file.nodes import process_property_data, process_property_data_ollama, classify_and_prepare_image_data, assign_images_to_template

summarization = StateGraph(PropertyDataState)

print("PROCESSING SUMMARIZATION GRAPH.")
summarization.add_node("process_property_data", process_property_data)
summarization.add_edge(START, "process_property_data")
summarization.add_edge("process_property_data", END)

summarization.add_node("process_property_data_ollama", process_property_data_ollama)
summarization.add_edge(START, "process_property_data_ollama")
summarization.add_edge("process_property_data_ollama", END)

summarization.add_node("classify_images", classify_and_prepare_image_data)
summarization.add_node("assign_images", assign_images_to_template)

# Link the new image processing nodes in sequence
summarization.add_edge(START, "classify_images")
summarization.add_edge("classify_images", "assign_images")
summarization.add_edge("assign_images", END)

summarization_app = summarization.compile()


