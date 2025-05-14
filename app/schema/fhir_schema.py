from pydantic import BaseModel


class FindPatients(BaseModel):
    access_token: str


class RegisterFhirApp(BaseModel):
    emr_base_url: str


class GetFhirAppToken(BaseModel):
    username: str
    password: str


class FhirSession(BaseModel):
    client_id: str
    url: str
    access_token: str
    refresh_token: str
