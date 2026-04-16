from typing import Literal
from pydantic import BaseModel, Field


School = Literal["GP", "MS"]
Sex = Literal["F", "M"]
Address = Literal["U", "R"]
FamSize = Literal["LE3", "GT3"]
PStatus = Literal["T", "A"]
YesNo = Literal["yes", "no"]
Job = Literal["teacher", "health", "services", "at_home", "other"]
Reason = Literal["home", "reputation", "course", "other"]
Guardian = Literal["mother", "father", "other"]


class StudentBase(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    school: School
    sex: Sex
    age: int = Field(ge=15, le=22)
    address: Address
    famsize: FamSize
    Pstatus: PStatus
    Medu: int = Field(ge=0, le=4)
    Fedu: int = Field(ge=0, le=4)
    Mjob: Job
    Fjob: Job
    reason: Reason
    guardian: Guardian
    traveltime: int = Field(ge=1, le=4)
    studytime: int = Field(ge=1, le=4)
    failures: int = Field(ge=0, le=4)
    schoolsup: YesNo
    famsup: YesNo
    paid: YesNo
    activities: YesNo
    nursery: YesNo
    higher: YesNo
    internet: YesNo
    romantic: YesNo
    famrel: int = Field(ge=1, le=5)
    freetime: int = Field(ge=1, le=5)
    goout: int = Field(ge=1, le=5)
    Dalc: int = Field(ge=1, le=5)
    Walc: int = Field(ge=1, le=5)
    health: int = Field(ge=1, le=5)
    absences: int = Field(ge=0, le=93)
    G1: int = Field(ge=0, le=20)
    G2: int = Field(ge=0, le=20)
    G3: int = Field(ge=0, le=20)


class StudentCreate(StudentBase):
    pass


class StudentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    absences: int | None = Field(default=None, ge=0, le=93)
    G1: int | None = Field(default=None, ge=0, le=20)
    G2: int | None = Field(default=None, ge=0, le=20)
    G3: int | None = Field(default=None, ge=0, le=20)
