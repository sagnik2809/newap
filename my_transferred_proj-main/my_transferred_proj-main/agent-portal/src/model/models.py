from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class PropertyDataModel(BaseModel):
    community_name: Optional[str]
    overview: Optional[str]
    features: Optional[List[str]]
    neighborhood: Optional[str]
    neighborhood_map_link: Optional[str]
    school_details: Optional[List[str]]
    amenities_details: Optional[List[str]]
    builder_details: Optional[str]
    #images: Optional[List[str]]
    #images: Optional[str]  # Assuming images are URLs

class PropertyInputData(BaseModel):
    property_data: PropertyDataModel
    template_data: Dict[str, Any]