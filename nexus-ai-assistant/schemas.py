from pydantic import BaseModel, Field, field_validator


class WeatherInput(BaseModel):
    city: str = Field(
        min_length=2, max_length=100, description="City name, for example Dhaka"
    )

    @field_validator("city")
    @classmethod
    def clean_city(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("City cannot be empty")

        return value


class CurrencyInput(BaseModel):
    amount: float = Field(gt=0, le=1_000_000_000)
    from_currency: str = Field(min_length=3, max_length=3)
    to_currency: str = Field(min_length=3, max_length=3)

    @field_validator("from_currency", "to_currency")
    @classmethod
    def uppercase_currency(cls, value: str) -> str:
        value = value.strip().upper()

        if not value.isalpha():
            raise ValueError("Currency must contain letters only")

        return value


class TimeInput(BaseModel):
    timezone: str = Field(
        min_length=3,
        max_length=100,
        description="IANA timezone, for example Asia/Dhaka",
    )
