from typing_extensions import TypedDict
from typing import Annotated, Optional, List, Dict, Any
from operator import add

class PropertyDataFields(TypedDict):
    community_name: List[Optional[str]]
    overview: List[Optional[str]]
    features: List[List[str]]
    neighborhood: List[Optional[str]]
    neighborhood_map_link: List[Optional[str]]
    school_details: List[List[str]]
    amenities_details: List[List[str]]
    builder_details: List[Optional[str]]
    #images: List[List[Optional[str]]]
    #images: List[Optional[str]]



class PropertyDataState(TypedDict):
    property_data: PropertyDataFields
    template_data: Optional[Dict[str, Any]]
    text_json: Dict[Any, Any]
    response: Annotated[list[str], add]
    image_json: Dict[str, Any]
    classified_images: List[Dict[str, Any]]
    image_urls: List[str]  