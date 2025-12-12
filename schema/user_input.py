from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Literal, Annotated
from config.city_tier import tier_1_cities, tier_2_cities



# pydantic model for input data validation
class UserInput(BaseModel):
    age: Annotated[int,Field(...,gt=0, lt=120, description="Age of the user")]
    weight: Annotated[float,Field(...,gt=0, lt=200, description="Weight in kgs")]
    height: Annotated[float,Field(...,gt=0, lt=2.5, description="Height of user in meters")]
    income_lpa: Annotated[float,Field(...,gt=0, description="Income in LPA")]
    smoker: Annotated[Literal['yes', 'no'], Field(..., description="Whether the user is a smoker or not")]
    city: Annotated[str, Field(..., description="City of residence")]
    occupation:  Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'], Field(..., description='Occupation of the user')]
    

    # validator to normalize city names like if user inputs "mumbai" it will be converted to "Mumbai"
    @field_validator('city')
    @classmethod
    def normalize_city(cls, v: str) -> str:
        v=v.strip().title()
        return v
    
    # computed field for BMI
    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height ** 2)
    
    # computed field for lifestyle risk score based on smoker and bmi
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker == 'yes' or self.bmi > 30:
            return 'high'
        elif self.bmi >= 25:
            return 'medium'
        else:
            return 'low'
        
    # computed field on the basis of age group
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return 'young'
        elif self.age <= 45:
            return 'middle_aged'
        else:
            return 'senior'
        
    # computed field on the basis of city tier
    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3