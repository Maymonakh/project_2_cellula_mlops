
from pydantic import BaseModel, Field, ConfigDict


class HouseFeatures(BaseModel):
    model_config = ConfigDict(extra="forbid")

    bedrooms: int = Field(gt=0)
    bathrooms: float = Field(gt=0)
    sqft_living: float = Field(gt=0)
    sqft_lot: float = Field(gt=0)
    floors: float = Field(gt=0)
    waterfront: int = Field(ge=0, le=1)
    view: int = Field(ge=0, le=4)
    condition: int = Field(ge=1, le=5)
    sqft_above: float = Field(gt=0)
    sqft_basement: float = Field(ge=0)
    yr_built: int = Field(gt=0)
    yr_renovated: int = Field(ge=0)
    city: str = Field(min_length=1)
    statezip: str = Field(min_length=1)
    sale_month: int = Field(ge=1, le=12)
    is_renovated: int = Field(ge=0, le=1)


class PredictionResponse(BaseModel):
    predicted_price: float
