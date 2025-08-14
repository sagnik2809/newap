from src.model.models import PropertyDataModel, PropertyInputData
from src.graph_file.graphs import summarization_app
from fastapi.responses import JSONResponse
from fastapi import APIRouter, status, Request
import json
from src.utils import update_text_elements, properties_to_feature_dict, extract_all_photos
from src.graph_file.nodes import classify_real_estate_image_url, classify_images_and_collect_results

router = APIRouter(tags=["llm"], responses={404: {"description": "Not Found"}})

@router.post("/summarize")
async def summarize_property(data: Request):
    try:
        property_data =[
    {
        "@odata.context": "https://api.mlsprovider.com/odata/$metadata#Property",
        "value": [
            {
                "ListingKey": "abc-xyz-123",
                "ListingId": "MLS123456",
                "StandardStatus": "Active",
                "ListingContractDate": "2025-06-01T00:00:00Z",
                "PropertyType": "Residential",
                "PropertySubType": "Single Family Residence",
                "ListPrice": 725000,
                "OriginalListPrice": 750000,
                "BedroomsTotal": 4,
                "BathroomsTotalInteger": 3,
                "BathroomsFull": 2,
                "BathroomsHalf": 1,
                "LivingArea": 2750,
                "LotSizeArea": 0.35,
                "LotSizeUnits": "Acres",
                "YearBuilt": 2018,
                "StreetNumber": "1234",
                "StreetName": "Oakwood",
                "StreetSuffix": "Dr",
                "City": "San Diego",
                "StateOrProvince": "CA",
                "PostalCode": "92129",
                "Country": "USA",
                "Latitude": 32.9876,
                "Longitude": -117.1234,
                "PublicRemarks": "This beautifully maintained 4-bedroom home features modern updates, a spacious backyard, and is located in a quiet cul-de-sac near top-rated schools.",
                "Photos": [
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033924-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033932-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033929-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033933-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033938-250311.jpg?maxWidth=1920"
                ],
                "ListAgentName": "John Smith",
                "ListAgentEmail": "john.smith@realtygroup.com",
                "ListOfficeName": "Sunshine Realty",
                "ListOfficePhone": "619-555-1234",
                "ModificationTimestamp": "2025-07-15T16:45:00Z",
                "MlsStatus": "Active",
                "Cooling": "Central Air",
                "Heating": "Forced Air",
                "GarageSpaces": 2,
                "AssociationFee": 150,
                "AssociationFeeFrequency": "Monthly"
            }
        ],
        "community_name": "Courtyards at Traditions",
        "overview": "Nestled in a premier San Diego location, Courtyards at Traditions is a gated residential community offering 42 beautifully designed ranch-style and two-story homes. Residents enjoy quiet streets, manicured landscapes, and easy access to schools, parks, and beaches. The community is designed for modern living with functional spaces, open layouts, and ample natural light.",
        "features": [
            "Golf Course",
            "Lake Access",
            "Community Park",
            "Walking & Biking Trails",
            "Gated Entrance",
            "Pet-Friendly Spaces"
        ],
        "neighborhood": "Located minutes from GA 400 and surrounded by lush green spaces, Courtyards at Traditions offers proximity to shopping centers, restaurants, and healthcare facilities. The neighborhood features tree-lined streets, pocket parks, and a welcoming environment.",
        "neighborhood_map_link": "https://maps.google.com/?q=32.9876,-117.1234",
        "school_details": [
            "Del Norte High School – Grades 9–12, Public, 1:18 Teacher Ratio, 2.1 miles away",
            "Oak Valley Middle School – Grades 6–8, Public, 1:20 Teacher Ratio, 1.8 miles away",
            "Willow Grove Elementary – Grades K–5, Public, 1:16 Teacher Ratio, 0.9 miles away"
        ],
        "amenities_details": [
            "Resort-style swimming pool and clubhouse",
            "Fully equipped fitness center",
            "Tennis and basketball courts",
            "Picnic areas with BBQ facilities",
            "On-site HOA office",
            "Community events and holiday celebrations"
        ],
        "builder_details": "Built by Traton Homes, a family-owned builder with over 50 years of experience in crafting high-quality homes. Known for innovative designs, sustainable building practices, and exceptional customer service."
    },
    {
        "@odata.context": "https://api.mlsprovider.com/odata/$metadata#Property",
        "value": [
            {
                "ListingKey": "xyz-987-uvw",
                "ListingId": "MLS654321",
                "StandardStatus": "Active",
                "ListingContractDate": "2025-07-10T00:00:00Z",
                "PropertyType": "Residential",
                "PropertySubType": "Townhouse",
                "ListPrice": 589000,
                "OriginalListPrice": 599000,
                "BedroomsTotal": 3,
                "BathroomsTotalInteger": 3,
                "BathroomsFull": 2,
                "BathroomsHalf": 1,
                "LivingArea": 1985,
                "LotSizeArea": 0.12,
                "LotSizeUnits": "Acres",
                "YearBuilt": 2021,
                "StreetNumber": "567",
                "StreetName": "Maplewood",
                "StreetSuffix": "Ln",
                "City": "Austin",
                "StateOrProvince": "TX",
                "PostalCode": "78738",
                "Country": "USA",
                "Latitude": 30.3105,
                "Longitude": -97.9256,
                "PublicRemarks": "Stylish and energy-efficient 3-bedroom townhouse featuring open-concept living, a gourmet kitchen, and a private rooftop terrace with city skyline views. Located within walking distance to shops, restaurants, and hiking trails.",
                "Photos": [
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033931-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033940-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033928-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033927-250311.jpg?maxWidth=1920"
                ],
                "ListAgentName": "Emily Johnson",
                "ListAgentEmail": "emily.johnson@hillcountryhomes.com",
                "ListOfficeName": "Hill Country Homes Realty",
                "ListOfficePhone": "512-555-9876",
                "ModificationTimestamp": "2025-08-02T14:20:00Z",
                "MlsStatus": "Active",
                "Cooling": "Central Air",
                "Heating": "Electric",
                "GarageSpaces": 2,
                "AssociationFee": 220,
                "AssociationFeeFrequency": "Monthly"
            }
        ],
        "community_name": "Maplewood Heights",
        "overview": "Nestled in the beautiful Texas Hill Country, Maplewood Heights is a private townhouse community designed for convenience and modern living. With scenic hilltop views, eco-friendly construction, and easy access to Austin's attractions, residents enjoy a vibrant yet peaceful lifestyle.",
        "features": [
            "Infinity Pool",
            "Fitness Studio",
            "Community Garden",
            "Walking Trails",
            "Dog Park",
            "Gated Access"
        ],
        "neighborhood": "Located in the heart of Lakeway, Maplewood Heights offers quick access to Lake Travis, shopping centers, dining hotspots, and acclaimed golf courses. The neighborhood blends small-town charm with modern amenities.",
        "neighborhood_map_link": "https://maps.google.com/?q=30.3105,-97.9256",
        "school_details": [
            "Lake Travis High School – Grades 9–12, Public, 1:18 Teacher Ratio, 3.5 miles away",
            "Hudson Bend Middle School – Grades 6–8, Public, 1:20 Teacher Ratio, 2.8 miles away",
            "Serene Hills Elementary – Grades K–5, Public, 1:15 Teacher Ratio, 1.2 miles away"
        ],
        "amenities_details": [
            "Rooftop lounge with panoramic city views",
            "Fully equipped co-working space",
            "Outdoor fire pits and lounge areas",
            "Secure package delivery lockers",
            "On-site property management",
            "Seasonal community events"
        ],
        "builder_details": "Developed by VistaBuild Communities, an award-winning Texas builder renowned for sustainable construction, innovative floor plans, and premium finishes that enhance daily living."
    },
    {
        "@odata.context": "https://api.mlsprovider.com/odata/$metadata#Property",
        "value": [
            {
                "ListingKey": "qwe-321-rst",
                "ListingId": "MLS112233",
                "StandardStatus": "Active",
                "ListingContractDate": "2025-08-07T00:00:00Z",
                "PropertyType": "Residential",
                "PropertySubType": "Townhouse",
                "ListPrice": 542000,
                "OriginalListPrice": 555000,
                "BedroomsTotal": 3,
                "BathroomsTotalInteger": 2,
                "BathroomsFull": 2,
                "BathroomsHalf": 0,
                "LivingArea": 1720,
                "LotSizeArea": 0.10,
                "LotSizeUnits": "Acres",
                "YearBuilt": 2022,
                "StreetNumber": "809",
                "StreetName": "Cedar Grove",
                "StreetSuffix": "Way",
                "City": "Austin",
                "StateOrProvince": "TX",
                "PostalCode": "78748",
                "Country": "USA",
                "Latitude": 30.1729,
                "Longitude": -97.8251,
                "PublicRemarks": "Immaculate contemporary 3-bedroom townhouse with sleek finishes, open living spaces, and a private covered patio. Located in a quiet, gated community with easy access to downtown Austin, parks, and top-rated schools.",
                "Photos": [
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033934-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033930-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033936-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033939-250311.jpg?maxWidth=1920"
                ],
                "ListAgentName": "Marcus Lee",
                "ListAgentEmail": "marcus.lee@lonestarhomes.com",
                "ListOfficeName": "Lone Star Homes Realty",
                "ListOfficePhone": "512-555-2408",
                "ModificationTimestamp": "2025-08-10T15:30:00Z",
                "MlsStatus": "Active",
                "Cooling": "Central Air",
                "Heating": "Natural Gas",
                "GarageSpaces": 2,
                "AssociationFee": 195,
                "AssociationFeeFrequency": "Monthly"
            }
        ],
        "community_name": "Cedar Grove Enclave",
        "overview": "Cedar Grove Enclave is a boutique collection of modern townhouses that blends tranquility and convenience. Residents enjoy thoughtfully landscaped grounds, energy-efficient home designs, and quick routes to shopping and major Austin employers.",
        "features": [
            "Resort-style pool",
            "Outdoor lounge areas",
            "Fitness center",
            "Pet-friendly dog runs",
            "Gated entry",
            "Community garden plots"
        ],
        "neighborhood": "South Austin’s Cedar Grove Enclave is ideally situated near scenic greenbelts, local coffee shops, and trendy eateries. This friendly neighborhood features walkable streets, excellent transit access, and an active HOA.",
        "neighborhood_map_link": "https://maps.google.com/?q=30.1729,-97.8251",
        "school_details": [
            "Bowie High School – Grades 9–12, Public, 1:17 Teacher Ratio, 2.3 miles away",
            "Bailey Middle School – Grades 6–8, Public, 1:18 Teacher Ratio, 1.7 miles away",
            "Kocurek Elementary School – Grades K–5, Public, 1:15 Teacher Ratio, 0.8 miles away"
        ],
        "amenities_details": [
            "Heated swimming pool and sun deck",
            "Wireless co-working lounge",
            "BBQ grills and picnic lawns",
            "Secure bike storage",
            "On-site maintenance team",
            "Monthly movie nights and yoga classes"
        ],
        "builder_details": "Developed by Harmony Urban Builders, a leader in sustainable communities focused on novel design and lasting quality. The company is committed to eco-friendly materials, strong homeowner support, and smart-home upgrades as standard."
    },
    {
        "@odata.context": "https://api.mlsprovider.com/odata/$metadata#Property",
        "value": [
            {
                "ListingKey": "mno-456-pqr",
                "ListingId": "MLS778899",
                "StandardStatus": "Active",
                "ListingContractDate": "2025-08-09T00:00:00Z",
                "PropertyType": "Residential",
                "PropertySubType": "Single Family Residence",
                "ListPrice": 648500,
                "OriginalListPrice": 660000,
                "BedroomsTotal": 4,
                "BathroomsTotalInteger": 3,
                "BathroomsFull": 3,
                "BathroomsHalf": 0,
                "LivingArea": 2350,
                "LotSizeArea": 0.28,
                "LotSizeUnits": "Acres",
                "YearBuilt": 2019,
                "StreetNumber": "1520",
                "StreetName": "Willow Creek",
                "StreetSuffix": "Ct",
                "City": "Raleigh",
                "StateOrProvince": "NC",
                "PostalCode": "27614",
                "Country": "USA",
                "Latitude": 35.9391,
                "Longitude": -78.6328,
                "PublicRemarks": "Elegant 4-bedroom home in a quiet cul-de-sac featuring an open floor plan, chef’s kitchen with quartz countertops, and a spacious screened porch overlooking a wooded backyard. Located near top-rated schools, shopping, and parks.",
                "Photos": [
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033935-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033926-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033941-250311.jpg?maxWidth=1920"
                ],
                "ListAgentName": "Sarah Thompson",
                "ListAgentEmail": "sarah.thompson@capitalcityhomes.com",
                "ListOfficeName": "Capital City Homes Realty",
                "ListOfficePhone": "919-555-4820",
                "ModificationTimestamp": "2025-08-10T17:45:00Z",
                "MlsStatus": "Active",
                "Cooling": "Central Air",
                "Heating": "Natural Gas",
                "GarageSpaces": 2,
                "AssociationFee": 180,
                "AssociationFeeFrequency": "Quarterly"
            }
        ],
        "community_name": "Willow Creek Estates",
        "overview": "Willow Creek Estates is a peaceful residential neighborhood offering a mix of modern single-family homes and lush natural surroundings. Residents enjoy a tight-knit community atmosphere, tree-lined streets, and easy access to Raleigh’s vibrant city life.",
        "features": [
            "Community clubhouse",
            "Walking trails",
            "Children’s playground",
            "Swimming pool",
            "Picnic pavilions",
            "Basketball court"
        ],
        "neighborhood": "Situated in North Raleigh, Willow Creek Estates combines suburban serenity with urban convenience. Nearby you’ll find top-notch dining, shopping centers, and access to major highways for a quick commute.",
        "neighborhood_map_link": "https://maps.google.com/?q=35.9391,-78.6328",
        "school_details": [
            "Wakefield High School – Grades 9–12, Public, 1:19 Teacher Ratio, 2.5 miles away",
            "Wakefield Middle School – Grades 6–8, Public, 1:20 Teacher Ratio, 2.2 miles away",
            "Wakefield Elementary School – Grades K–5, Public, 1:17 Teacher Ratio, 1.1 miles away"
        ],
        "amenities_details": [
            "Resort-style swimming pool",
            "Clubhouse with event space",
            "Grill and picnic areas",
            "Community garden",
            "Tennis courts",
            "Seasonal neighborhood events"
        ],
        "builder_details": "Constructed by Evergreen Homes, a locally respected builder known for energy-efficient designs, quality craftsmanship, and exceptional customer care."
    },
    {
        "@odata.context": "https://api.mlsprovider.com/odata/$metadata#Property",
        "value": [
            {
                "ListingKey": "ghi-789-jkl",
                "ListingId": "MLS447799",
                "StandardStatus": "Active",
                "ListingContractDate": "2025-08-11T00:00:00Z",
                "PropertyType": "Residential",
                "PropertySubType": "Single Family Residence",
                "ListPrice": 715000,
                "OriginalListPrice": 729000,
                "BedroomsTotal": 5,
                "BathroomsTotalInteger": 4,
                "BathroomsFull": 3,
                "BathroomsHalf": 1,
                "LivingArea": 3120,
                "LotSizeArea": 0.42,
                "LotSizeUnits": "Acres",
                "YearBuilt": 2020,
                "StreetNumber": "890",
                "StreetName": "Silver Birch",
                "StreetSuffix": "Pl",
                "City": "Franklin",
                "StateOrProvince": "TN",
                "PostalCode": "37067",
                "Country": "USA",
                "Latitude": 35.9272,
                "Longitude": -86.8215,
                "PublicRemarks": "Spacious and impeccably designed 5-bedroom home with a luxurious primary suite, gourmet kitchen with custom cabinetry, and a finished basement. Large fenced backyard with patio, perfect for entertaining. Located in a top-rated school district.",
                "Photos": [
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033937-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033925-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033924-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033932-250311.jpg?maxWidth=1920"
                ],
                "ListAgentName": "David Miller",
                "ListAgentEmail": "david.miller@southernhavenrealty.com",
                "ListOfficeName": "Southern Haven Realty",
                "ListOfficePhone": "615-555-7832",
                "ModificationTimestamp": "2025-08-11T10:05:00Z",
                "MlsStatus": "Active",
                "Cooling": "Central Air",
                "Heating": "Natural Gas",
                "GarageSpaces": 3,
                "AssociationFee": 200,
                "AssociationFeeFrequency": "Quarterly"
            }
        ],
        "community_name": "Silver Birch Meadows",
        "overview": "Silver Birch Meadows is an upscale residential community featuring spacious homes, serene landscapes, and a focus on family-friendly amenities. With a peaceful suburban feel and close proximity to downtown Franklin, it offers the perfect blend of tranquility and convenience.",
        "features": [
            "Clubhouse",
            "Community swimming pool",
            "Walking and biking trails",
            "Playground",
            "Tennis courts",
            "Gated entrance"
        ],
        "neighborhood": "Located minutes from Cool Springs and historic downtown Franklin, Silver Birch Meadows offers residents easy access to local dining, boutique shopping, and entertainment venues, as well as major commuter routes.",
        "neighborhood_map_link": "https://maps.google.com/?q=35.9272,-86.8215",
        "school_details": [
            "Centennial High School – Grades 9–12, Public, 1:18 Teacher Ratio, 2.6 miles away",
            "Freedom Middle School – Grades 6–8, Public, 1:17 Teacher Ratio, 2.0 miles away",
            "Moore Elementary School – Grades K–5, Public, 1:15 Teacher Ratio, 1.3 miles away"
        ],
        "amenities_details": [
            "Community pool with sundeck",
            "Fully equipped fitness room",
            "Covered picnic pavilion",
            "Sand volleyball court",
            "On-site management office",
            "Seasonal festivals and community events"
        ],
        "builder_details": "Built by Cumberland Homes, a Tennessee-based builder recognized for meticulous craftsmanship, eco-conscious materials, and customizable home designs tailored to modern living."
    },
    {
        "@odata.context": "https://api.mlsprovider.com/odata/$metadata#Property",
        "value": [
            {
                "ListingKey": "rst-258-uvw",
                "ListingId": "MLS559922",
                "StandardStatus": "Active",
                "ListingContractDate": "2025-08-11T00:00:00Z",
                "PropertyType": "Residential",
                "PropertySubType": "Single Family Residence",
                "ListPrice": 682500,
                "OriginalListPrice": 695000,
                "BedroomsTotal": 4,
                "BathroomsTotalInteger": 3,
                "BathroomsFull": 3,
                "BathroomsHalf": 0,
                "LivingArea": 2890,
                "LotSizeArea": 0.38,
                "LotSizeUnits": "Acres",
                "YearBuilt": 2021,
                "StreetNumber": "411",
                "StreetName": "Magnolia Ridge",
                "StreetSuffix": "Dr",
                "City": "Charlotte",
                "StateOrProvince": "NC",
                "PostalCode": "28277",
                "Country": "USA",
                "Latitude": 35.0549,
                "Longitude": -80.8217,
                "PublicRemarks": "Beautifully crafted 4-bedroom home with an open-concept floor plan, gourmet kitchen with double ovens, and a spacious bonus room upstairs. Outdoor living includes a covered patio and a meticulously landscaped backyard.",
                "Photos": [
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033939-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033940-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033935-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033928-250311.jpg?maxWidth=1920",
                    "https://nhs-dynamic-secure.akamaized.net/Images/Homes/MeritageHomes/91033937-250311.jpg?maxWidth=1920"
                ],
                "ListAgentName": "Olivia Carter",
                "ListAgentEmail": "olivia.carter@carolinahomesrealty.com",
                "ListOfficeName": "Carolina Homes Realty",
                "ListOfficePhone": "704-555-8821",
                "ModificationTimestamp": "2025-08-11T11:15:00Z",
                "MlsStatus": "Active",
                "Cooling": "Central Air",
                "Heating": "Natural Gas",
                "GarageSpaces": 2,
                "AssociationFee": 175,
                "AssociationFeeFrequency": "Quarterly"
            }
        ],
        "community_name": "Magnolia Ridge Estates",
        "overview": "Magnolia Ridge Estates offers a blend of modern luxury and Southern charm. This private community is known for its spacious homes, tree-lined streets, and access to exclusive resident amenities.",
        "features": [
            "Resort-style pool",
            "Modern fitness center",
            "Walking trails",
            "Children's playground",
            "Picnic and BBQ areas",
            "Tennis and pickleball courts"
        ],
        "neighborhood": "Located in the sought-after Ballantyne area of Charlotte, Magnolia Ridge Estates provides residents with premier shopping, dining, and entertainment options just minutes away, along with excellent schools.",
        "neighborhood_map_link": "https://maps.google.com/?q=35.0549,-80.8217",
        "school_details": [
            "Ardrey Kell High School – Grades 9–12, Public, 1:18 Teacher Ratio, 2.4 miles away",
            "Community House Middle School – Grades 6–8, Public, 1:19 Teacher Ratio, 1.9 miles away",
            "Hawk Ridge Elementary School – Grades K–5, Public, 1:16 Teacher Ratio, 1.2 miles away"
        ],
        "amenities_details": [
            "Olympic-sized swimming pool",
            "Fully equipped fitness center",
            "Community clubhouse with kitchen",
            "Outdoor lounge with fire pits",
            "Basketball and pickleball courts",
            "Seasonal social events for residents"
        ],
        "builder_details": "Developed by Southern Crest Builders, a regional leader in crafting high-end residences with a commitment to quality construction, energy efficiency, and timeless design."
    }
]
        
       # Extract all image URLs from the property data
        print("\n\nExtracting all image URLs from property data.")
        all_image_urls = extract_all_photos(property_data)
        print(f"Extracted {len(all_image_urls)} image URLs.")

        # Classify images and collect label and confidence results
        # Note: This is synchronous and may be slow for many URLs; consider async/batch for production
        classified_results = classify_images_and_collect_results(
            all_image_urls,
            classify_real_estate_image_url
        )

        # Print classification results (optional debugging)3
        print('\n\n\n\n Image classification results in a list of dictionaries: \n')
        for item in classified_results:
            print(item)

        # Convert properties to feature dictionary for summarization
        feature_dict = properties_to_feature_dict(property_data)

        # Parse incoming JSON template data from request body
        template_data = await data.json()
        if not template_data:
            raise ValueError("Missing 'template_data' in request.")

        # Prepare payload for summarization app
        payload = {
            "property_data": feature_dict,
            "template_data": template_data
        }

        print('\nFeature Data:', feature_dict)
        print('\nTemplate Data:', template_data)

        # Invoke summarization application (sync call assumed)
        summarization_response = summarization_app.invoke(payload)
        summary_json = summarization_response.get("response", [])

        print('\nSummary JSON:', summary_json)

        # Update text elements in the template with summarization results
        final_response = update_text_elements(payload.get("template_data"), summary_json[0] if summary_json else {})

        print('\nFinal response:', final_response)

        return JSONResponse(status_code=200, content=final_response)

    except Exception as e:
        print(f"Error in summarize_property: {e}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"error": str(e)}
        )