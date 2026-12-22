from urllib.parse import urlparse
from pydantic import BaseModel, Field, HttpUrl, field_validator


class RoastRequest(BaseModel):
    url: HttpUrl
    tone: str = Field(default="sharp_but_constructive", min_length=3, max_length=60)

    @field_validator("url")
    @classmethod
    def block_local_or_private_hosts(cls, value: HttpUrl) -> HttpUrl:
        host = (urlparse(str(value)).hostname or "").lower()
        blocked_hosts = {"localhost", "127.0.0.1", "0.0.0.0", "::1"}
        if host in blocked_hosts or host.endswith(".local"):
            raise ValueError("Local or private host URLs are not allowed.")
        return value


class RoastReport(BaseModel):
    url: str
    overall_score: int = Field(ge=0, le=100)
    top_issues: list[str] = Field(min_length=1, max_length=5)
    quick_wins: list[str] = Field(min_length=1, max_length=5)