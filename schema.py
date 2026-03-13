from typing import Optional, List, Literal, Union
from openai import OpenAI
from enum import Enum
from typing import Optional, List
import json
from pydantic import BaseModel, Field

# Enums
class TransactionType(str, Enum):
    buy = "buy"
    sell = "sell"
    rent = "rent"
    lend = "lend"

class PropertyType(str, Enum):
    apartment = "apartment"
    house = "house"
    townhouse = "townhouse"
    commercial_property = "commercial_property"
    land = "land"
    plot = "plot"

class CurrencyCode(str, Enum):
    EUR = "EUR"
    GBP = "GBP"
    USD = "USD"

class LandPurpose(str, Enum):
    residential = "residential"
    commercial = "commercial"
    agricultural = "agricultural"
    industrial = "industrial"
    mixed_use = "mixed-use"


# Nested models
class Location(BaseModel):
    country: Optional[str] = Field(
        None, description="Country of the property.")
    city: Optional[str] = Field(
        None, description="City of the property.")
    address: Optional[str] = Field(
        None, description="Street address of the property.")
    postal_code: Optional[str] = Field(
        None, description="Postal or ZIP code of the property's location.")

    class Config:
        extra = "forbid"

class Agent(BaseModel):
    company_name: Optional[str] = Field(
        None, description="Name of the real estate agency or company representing the property.")
    agent_name: Optional[str] = Field(
        None, description="Name of the agent representing the property.")
    phone: Optional[str] = Field(
        None, description="Primary contact phone number for the agent.")
    email: Optional[str] = Field(
        None, description="Email address of the agent.")
    whatsapp: Optional[str] = Field(
        None, description="WhatsApp contact for the agent.")
    viber: Optional[str] = Field(
        None, description="Viber contact for the agent.")
    geolocation: Optional[str] = Field(
        None, description="Geolocation coordinates (latitude,longitude) of the agent's office.")
    source_site: Optional[str] = Field(
        None, description="Source website where the property is listed.")
    url: Optional[str] = Field(
        None, description="URL of the property listing.")

    class Config:
        extra = "forbid"

# class Utilities_Available(BaseModel):
#     water: Optional[bool] = Field(
#         None, description="Whether water utility is available on the property.")
#     electricity: Optional[bool] = Field(
#         None, description="Whether electricity utility is available on the property.")
#     sewage: Optional[bool] = Field(
#         None, description="Whether sewage system is available on the property.")
#     internet: Optional[bool] = Field(
#         None, description="Whether internet connection is available on the property.")
#     gas: Optional[bool] = Field(
#         None, description="Whether gas utility is available on the property.")

#     class Config:
#         extra = "forbid"

class Utilities_Available(str, Enum):
    water = "water"
    electricity = "electricity"
    sewage = "sewage"
    internet = "internet"
    gas = "gas"
    

class Nearby_Infrastructure_meters(BaseModel):
    School: Optional[float] = Field(
        None, description="Distance in meters to the nearest school.")
    Hospital: Optional[float] = Field(
        None, description="Distance in meters to the nearest hospital.")
    University: Optional[float] = Field(
        None, description="Distance in meters to the nearest university.")
    Shopping_Centers: Optional[float] = Field(
        None, description="Distance in meters to the nearest shopping center.")
    Supermarkets: Optional[float] = Field(
        None, description="Distance in meters to the nearest supermarket.")
    Kindergarden: Optional[float] = Field(
        None, description="Distance in meters to the nearest kindergarten.")
    Playground: Optional[float] = Field(
        None, description="Distance in meters to the nearest playground.")
    Park: Optional[float] = Field(
        None, description="Distance in meters to the nearest park.")
    Sea: Optional[float] = Field(
        None, description="Distance in meters to the sea or waterfront.")
    Gym: Optional[float] = Field(
        None, description="Distance in meters to the nearest gym.")

    class Config:
        extra = "forbid"

class Nearby_Infrastructure(str, Enum):
    School = "School"
    Hospital = "Hospital"
    University = "University"
    Shopping_Centers = "Shopping_Centers"
    Supermarkets = "Supermarkets"
    Kindergarden = "Kindergarden"
    Playground = "Playground"
    Park = "Park"
    Sea = "Sea"
    Gym = "Gym"

class CommonBuildingAmenities(str, Enum):
    spa = "Spa Complex"
    steam_room = "Steam Room"
    sauna = "Sauna"
    swimming_pool = "Swimming Pool"
    home_cinema = "Home Cinema"
    gym = "Gym"
    roof_garden = "Roof Garden"
    game_room = "Game Room"
    lounge = "Common Lounge Area"
    study_room = "Study Room"
    phone_booth = "Phone Booth"

class LandOrPlot_type(str, Enum):
    plot = "plot"
    land = "land"

class road_type(str, Enum):
    paved_road = "paved road"
    gravel = "gravel"
    dirt_truck = "dirt truck"

class terrain_type(str, Enum):
    flat = "flat"
    hilly = "hilly"
    # mountainous = "mountainous"
    coastal = "coastal"
    forested = "forested"
    desert = "desert"
    sloped = "sloped"

class soil_quality(str, Enum):
    sandy = "sandy"
    clayey = "clayey"
    loamy = "loamy"
    rocky = "rocky"
    fertile = "fertile"
    poor = "poor"

class fencing_type(str, Enum):
    none = "none"
    wooden = "wooden"
    metal = "metal"
    stone = "stone"
    chain_link = "chain link"
    electric = "electric"

class ownership_status(str, Enum):
    freehold = "freehold"
    leasehold = "leasehold"
    shared_ownership = "shared ownership"
    joint_ownership = "joint ownership"
    encumbered = "encumbered"
    disputed = "disputed"

class environmental_impact(str, Enum):
    low = "low"
    moderate = "moderate"
    high = "high"
    critical = "critical"

class parking_space_type(str, Enum):
    garage = "garage"
    carport = "carport"
    open_parking = "open parking"
    street_parking = "street parking"
    underground_parking = "underground parking"
    surface_parking = "surface parking"

class building_extra_features(str, Enum):
    solar_panels = "solar panels"
    smart_home_technology = "smart home technology"
    energy_efficient_appliances = "energy efficient appliances"
    high_speed_internet = "high speed internet"
    sound_proofing = "sound proofing"
    fire_safety_features = "fire safety features"
    water_recycling_system = "water recycling system"
    green_roof = "green roof"
    concierge_service = "concierge service"
    storage_room = "storage room"
    cctv_security = "CCTV security"
    quiet_neighborhood = "quiet neighborhood"
    underfloor_heating = "underfloor heating"
    roof_garden = "roof garden"
    sea_view = "sea view"
    private_garden = "private garden"
    private_pool = "private pool"
    private_gym = "private gym"
    private_spa_complex = "private spa complex"
    private_home_cinema = "private home cinema"
    private_game_room = "private game room"
    roof_terrace = "roof terrace"
    covered_veranda = "covered veranda"
    open_veranda = "open veranda"
    pergola = "pergola"
    jaccuzzi = "jacuzzi"
    barbeque_area = "barbecue area"
    gated_complex = "gated complex"
    video_intercom = "video intercom"
    wine_cellar = "wine cellar"
    home_office = "home office"
    pantry = "pantry"
    laundry_room = "laundry room"
    electric_vehicle_charging = "electric vehicle charging"
    bycicle_storage = "bicycle storage"
    wheelchair_accessible = "wheelchair accessible"
    has_fireplace = "has fireplace"
    has_private_elevator = "has elevator"
    maids_room = "maids room"
    

class built_in_appliances(str, Enum):
    refrigerator = "refrigerator"
    oven = "oven"
    microwave = "microwave"
    dishwasher = "dishwasher"
    washing_machine = "washing machine"
    dryer = "dryer"
    stove = "stove"
    range_hood = "range hood"
    water_heater = "water heater"
    has_air_conditioner = "has air conditioner"
    has_heating_system = "has heating system"
    security_system = "security system"
    intercom_system = "intercom system"


# class seller_or_lender_requirements(str, Enum):
#     proof_of_income = "proof_of_income"
#     credit_score_check = "credit_score_check"
#     background_check = "background_check"
#     employment_verification = "employment_verification"
#     property_inspection = "property_inspection"
#     legal_documentation = "legal_documentation"
#     down_payment_proof = "down_payment_proof"
#     cash_offer_preference = "cash_offer_preference"
#     fast_closing_preference = "fast_closing_preference"


class RentalAgreementTerms(BaseModel):
    deposit_required: Optional[bool] = Field(
        None, description="Indicates whether a security deposit is required"
    )
    deposit_amount: Optional[float] = Field(
        None, description="Amount required for the security deposit, if applicable"
    )
    minimum_rental_period: Optional[int] = Field(
        None, description="Minimum rental period in months or days"
    )
    maximum_rental_period: Optional[int] = Field(
        None, description="Maximum rental period in months or days"
    )
    minimum_offer_amount: Optional[float] = Field(
        None, description="Minimum acceptable offer amount for the rental"
    )
    rent_due_day: Optional[int] = Field(
        None, description="Day of the month rent is typically due (e.g., 1 for the first day)"
    )
    desired_move_in_date: Optional[str] = Field(
        None, description="Desired move-in date for the rental"
    )
    utilities_included: Optional[bool] = Field(
        None, description="Whether utilities (electricity, water, etc.) are included in the rent"
    )
    furnished: Optional[bool] = Field(
        None, description="Whether the property is furnished"
    )
    pets_allowed: Optional[bool] = Field(
        None, description="Whether pets are allowed in the property"
    )
    smoking_allowed: Optional[bool] = Field(
        None, description="Whether smoking is allowed in the property"
    )
    subletting_allowed: Optional[bool] = Field(
        None, description="Whether subletting is allowed"
    )
    students_allowed: Optional[bool] = Field(
        None, description="Whether students are allowed to rent the property"
    )
    insurance_required: Optional[bool] = Field(
        None, description="Whether tenant insurance is required"
    )


class PurchaseAgreementTerms(BaseModel):
    minimum_offer_price: Optional[float] = Field(
        None, description="Minimum acceptable offer price from a buyer"
    )
    mortgage_preapproval_required: Optional[bool] = Field(
        None, description="Whether buyers need to provide mortgage pre-approval"
    )
    cash_only: Optional[bool] = Field(
        None, description="Whether only cash offers will be considered"
    )
    proof_of_funds_required: Optional[bool] = Field(
        None, description="Whether proof of funds is required for buyers"
    )
    background_check_required: Optional[bool] = Field(
        None, description="Whether a background check is required for buyers"
    )
    flexible_closing_date: Optional[bool] = Field(
        None, description="Whether the seller is open to negotiating the closing date"
    )
    preferred_closing_period_days: Optional[int] = Field(
        None, description="Ideal number of days to close the transaction"
    )
    subject_to_inspection: Optional[bool] = Field(
        None, description="Whether the offer is subject to property inspection"
    )
    legal_fees_shared: Optional[bool] = Field(
        None, description="Whether buyer and seller share the legal costs"
    )
    fixtures_and_fittings_included: Optional[bool] = Field(
        None, description="Whether the sale includes furniture, appliances, etc."
    )
    seller_financing_available: Optional[bool] = Field(
        None, description="Whether seller financing is offered"
    )
    title_deed_available: Optional[bool] = Field(
        None, description="Whether the title deed is available for immediate transfer"
    )

class HazardsAndRisks(str, Enum):
    flood_zone = "flood_zone"
    earthquake_zone = "earthquake_zone"
    wildfire_zone = "wildfire_zone"
    asbestos_present = "asbestos_present"
    mold_present = "mold_present"
    lead_paint = "lead_paint"
    smells_or_air_quality = "smells_or_air_quality"
    radon_levels_high = "radon_levels_high"
    structural_damage = "structural_damage"
    near_to_industrial_zone = "near_to_industrial_zone"
    high_crime_rates = "high_crime_rates"
    noise_pollution = "noise_pollution"
    environmental_contamination = "environmental_contamination"
    

# class HazardsAndRisks(BaseModel):
#     flood_zone: Optional[bool] = Field(
#         None, description="Indicates whether the property is located in a designated flood zone"
#     )
#     earthquake_zone: Optional[bool] = Field(
#         None, description="Indicates whether the property is in an earthquake-prone area"
#     )
#     wildfire_zone: Optional[bool] = Field(
#         None, description="Indicates whether the property is located in a wildfire risk area"
#     )
#     asbestos_present: Optional[bool] = Field(
#         None, description="Whether asbestos has been identified in the property"
#     )
#     mold_present: Optional[bool] = Field(
#         None, description="Whether mold has been detected or suspected"
#     )
#     lead_paint: Optional[bool] = Field(
#         None, description="Whether lead-based paint is present (common in older homes)"
#     )
#     smells_or_air_quality: Optional[bool] = Field(
#         None, description="Whether there are any unpleasant smells or poor air quality issues"
#     )
#     radon_levels_high: Optional[bool] = Field(
#         None, description="Whether high radon levels have been detected"
#     )
#     structural_damage: Optional[bool] = Field(
#         None, description="Whether the property has known structural issues (e.g. foundation cracks)"
#     )
#     proximity_to_industrial_zone: Optional[bool] = Field(
#         None, description="Whether the property is near a factory, power plant, or industrial site"
#     )
#     crime_rate_concern: Optional[bool] = Field(
#         None, description="Indicates whether the property is in an area with high crime rates"
#     )
#     noise_pollution: Optional[bool] = Field(
#         None, description="Whether the property is affected by high levels of noise (e.g. near airport/train)"
#     )
#     environmental_contamination: Optional[bool] = Field(
#         None, description="Whether the land or area has any known environmental contamination"
#     )

# Land-specific details
class land_details(BaseModel):
    land_or_plot: Optional[LandOrPlot_type] = Field(
        None, description="Type of e.g., 'plot' or 'land'.")
    is_divisible: Optional[bool] = Field(
        None, description="Indicates whether the land can be divided into smaller plots.")
    divisible_plots_count: Optional[int] = Field(
        None, description="Total number of individual plots available")
    plot_size: Optional[float] = Field(
        None, description="Size of the land plot in square meters.")
    land_purpose: Optional[LandPurpose] = Field(
        None, description="Designated purpose for the land: residential, commercial, agricultural, industrial, or mixed-use.")
    has_building_permission: Optional[bool] = Field(
        None, description="Whether building permission has been granted for this land.")
    is_under_construction: Optional[bool] = Field(
        None, description="Whether construction is currently ongoing on the land.")
    terrain_type_: Optional[List[terrain_type]] = Field(
        None, description="List of terrain characteristics present, e.g., flat, hilly, mountainous.")
    road_access: Optional[bool] = Field(
        None, description="True if the land has direct road access.")
    road_type_: Optional[road_type] = Field(
        None, description="Type of road access, e.g., 'paved road', 'gravel', or 'dirt truck'.")
    utilities_available_: Optional[List[Utilities_Available]] = Field(
        None, description="Utilities available on the land, such as water, electricity, sewage, internet, gas.")
    nearby_infrastructure_: Optional[List[Nearby_Infrastructure]] = Field(
        None, description="List of nearby infrastructure features, e.g., School, Hospital.")
    nearby_infrastructure_meters_: Nearby_Infrastructure_meters 
    # nearby_infrastructure_meters_: Optional[List[Nearby_Infrastructure_meters]] = Field(
    #     None, description="Distances in meters to each type of nearby infrastructure.")
    soil_quality_: Optional[soil_quality] = Field(
        None, description="Soil quality classification, e.g., sandy, clayey, loamy.")
    fencing_type_: Optional[fencing_type] = Field(
        None, description="Type of fencing present, if any.")
    has_fencing: Optional[bool] = Field(
        None, description="Whether the land is fenced.")
    ownership_status_: Optional[ownership_status] = Field(
        None, description="Current ownership status of the land.")
    legal_issues: Optional[bool] = Field(
        None, description="True if there are legal issues or disputes associated with the land.")
    environmental_impact_: Optional[environmental_impact] = Field(
        None, description="Environmental impact level, from low to critical.")
    building_density_percentage: Optional[float] = Field(
        None, description="Percentage of the land area that can be built upon, also known as building density.")
    alloweed_building_covereage_percentage: Optional[float] = Field(
        None, description="Allowed building coverage percentage of the land area, coverage ratio or footprint. ")
    allowed_building_height: Optional[float] = Field(
        None, description="Maximum permissible building height in meters.")
    allowed_facade_height: Optional[float] = Field(
        None, description="Maximum permissible facade height in meters.")
    is_vat_applicable: Optional[bool] = Field(
        None, description="Whether VAT is applicable to transactions for this land.")
    HazardsAndRisks_: Optional[List[HazardsAndRisks]] = Field(
        None, description="Known hazards and risks associated with the land, such as flood zones or contamination.")
    purchase_agreement_terms: PurchaseAgreementTerms
    has_built_objects: Optional[bool] = Field(
        None, description="Whether there are any built structures on the land.")
    amount_of_built_objects: Optional[int] = Field(
        None, description="Total number of built structures on the land, if any.")
    
    class Config:
        extra = "forbid"


# Building-specific details
class building_details(BaseModel):
    PurchaseAgreementTerms: PurchaseAgreementTerms
    RentalAgreementTerms: RentalAgreementTerms
    HazardsAndRisks_: Optional[List[HazardsAndRisks]] = Field(
        None, description="Known hazards and risks associated with the property.")
    number_of_bedrooms: Optional[int] = Field(
        None, description="Total number of bedrooms in the building.")
    number_of_bathrooms: Optional[int] = Field(
        None, description="Total number of bathrooms in the building.")
    number_of_toilet_rooms: Optional[int] = Field(
        None, description="Total number of separate toilet rooms.")
    year_of_construction: Optional[int] = Field(
        None, description="Year the building was constructed.")
    total_area_m2: Optional[float] = Field(
        None, description="Total built area of the property in square meters.")
    usable_area_m2: Optional[float] = Field(
        None, description="Usable interior area in square meters.")
    internal_area_m2: Optional[float] = Field(
        None, description="Internal area excluding external spaces in square meters.")
    external_area_m2: Optional[float] = Field(
        None, description="External area like terraces or balconies in square meters.")
    balcony_area_m2: Optional[float] = Field(
        None, description="Area of the balcony in square meters.")
    plot_size_m2: Optional[float] = Field(
        None, description="Size of the plot associated with the building in square meters.")
    is_furnished: Optional[bool] = Field(
        None, description="Whether the property is delivered furnished.")
    is_under_mortgage: Optional[bool] = Field(
        None, description="Whether there is an outstanding mortgage on the property.")
    is_under_construction: Optional[bool] = Field(
        None, description="Whether the building is currently under construction.")
    is_new_building: Optional[bool] = Field(
        None, description="True if the building is newly constructed.")
    has_parking_space: Optional[bool] = Field(
        None, description="Whether there is at least one parking space.")
    parking_space_type_: Optional[List[parking_space_type]] = Field(
        None, description="List of available parking space types.")
    floor_number: Optional[int] = Field(
        None, description="Floor number where the unit is located.")
    smooking_allowed: Optional[bool] = Field(
        None, description="Whether smoking is allowed inside the property.")
    pets_allowed: Optional[bool] = Field(
        None, description="Whether pets are allowed in the property.")
    has_garden: Optional[bool] = Field(
        None, description="True if the property has a private garden.")
    building_amenities: Optional[List[CommonBuildingAmenities]] = Field(
        None, description="List of shared building amenities.")
    nearby_infrastructure: Optional[List[Nearby_Infrastructure]] = Field(
        None, description="List of nearby infrastructure features.")
    nearby_infrastructure_meters: Optional[Nearby_Infrastructure_meters] = Field(
        None, description="Distances in meters to nearby infrastructure.")
    utilities_available: Optional[Utilities_Available] = Field(
        None, description="Utilities available in the building.")
    has_elevator: Optional[bool] = Field(
        None, description="Whether the building has an elevator.")
    building_extra_features_: Optional[List[building_extra_features]] = Field(
        None, description="Additional building features.")
    built_in_appliances_: Optional[List[built_in_appliances]] = Field(
        None, description="List of built-in appliances included with the property.")
    penthouse: Optional[bool] = Field(
        None, description="True if the unit is a penthouse.")
    number_of_floors: Optional[int] = Field(
        None, description="Total number of floors in the building.")
    has_attic: Optional[bool] = Field(
        None, description="Whether the building has an attic.")
    has_basement: Optional[bool] = Field(
        None, description="Whether the building has a basement.")
    has_balcony: Optional[bool] = Field(
        None, description="Whether the unit has a balcony.")
    renovation_year: Optional[int] = Field(
        None, description="Year of the last renovation.")
    energy_efficiency_rating: Optional[str] = Field(
        None, description="Energy efficiency rating of the building, if available.")
    is_vat_applicable: Optional[bool] = Field(
        None, description="Whether VAT is applicable to this property.")
    is_title_deed_available: Optional[bool] = Field(
        None, description="Whether the title deed is available for transfer.")
    common_expenses_paid_by_tenant: Optional[bool] = Field(
        None, description="True if common area expenses are paid by the tenant.")
    # seller_or_lender_requirements_: Optional[List[seller_or_lender_requirements]] = Field(
    #     None, description="Requirements set by the seller or lender for prospective buyers or renters.")

    class Config:
        extra = "forbid"

# Top-level model
class PropertyData(BaseModel):
    transaction_type: TransactionType 
    property_type: PropertyType 
    location: Location 
    price: float
    currency_code: Optional[CurrencyCode] = Field(
        None, description="Currency code associated with the price.")
    agent: Agent
    land_details_: Optional[land_details] = Field(
        None, description="Land-specific attributes when the property is land.")
    building_details_: Optional[building_details] = Field(
        None, description="Building-specific attributes when the property is a built structure.")

    class Config:
        extra = "forbid"





if __name__ == "__main__":
    # Generate JSON Schema with descriptions for AI understanding
    print(json.dumps(PropertyData.model_json_schema(), indent=2))
    print(PropertyData)


