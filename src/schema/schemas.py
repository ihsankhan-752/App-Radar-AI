from typing import Literal
from pydantic import BaseModel, Field, HttpUrl


class CompetitorApp(BaseModel):
    app_name: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Name of the competitor app.",
    )
    platform: Literal["Google Play", "Apple App Store"] = Field(
        ...,
        description="App store where the app is listed.",
    )
    store_url: str = Field(
        ...,
        description="Direct, valid URL to the app store listing.",
    )
    rating_summary: str = Field(
        ...,
        description="Summary of the average star rating and review count (e.g., '4.6 stars from 12K reviews').",
    )
    monetization: str = Field(
        ...,
        min_length=2,
        description="Pricing and revenue model (e.g., 'Freemium with $9.99/mo subscription', 'Ad-supported').",
    )
    loved_features: list[str] = Field(
        ...,
        min_length=1,
        description="List of key features praised by users.",
    )
    user_complaints: list[str] = Field(
        ...,
        description="List of common bugs, missing features, or complaints from reviews.",
    )


class StoreIntelReport(BaseModel):
    platform: Literal["Google Play", "Apple App Store"] = Field(
        ...,
        description="Target app store for this intelligence report.",
    )
    competitors: list[CompetitorApp] = Field(
        ...,
        min_length=1,
        description="List of analyzed competitor apps on this platform.",
    )
    common_user_pain_points: list[str] = Field(
        ...,
        min_length=1,
        description="Recurring user frustrations identified across all listed competitors.",
    )