from pydantic import BaseModel, Field, ConfigDict


class Manufacturer(BaseModel):
    name: str = Field(min_length=1, description="Manufacturer name")
    country: str = Field(min_length=1, description="Manufacturer country")


class ProductCreate(BaseModel):
    name: str = Field(min_length=1, description="Product name")
    price: float = Field(gt=0, description="Product price")
    description: str = ""
    manufacturer: Manufacturer


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1)
    price: float | None = Field(default=None, gt=0)
    description: str | None = None
    manufacturer: Manufacturer | None = None

    model_config = ConfigDict(extra="forbid")
