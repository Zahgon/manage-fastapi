import subprocess
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, root_validator

from manage_fastapi.config import FASTAPI_VERSION
from manage_fastapi.constants import Database, License, PackageManager, PythonVersion


class AppContext(BaseModel):
    name: str
    folder_name: str
    snake_name: str

    @root_validator(pre=True)
    def validate_app(cls, values: dict):
        pass


class ProjectContext(BaseModel):
    name: str
    folder_name: str
    packaging: PackageManager

    username: Optional[str] = None
    email: Optional[EmailStr] = None

    python: PythonVersion
    fastapi: str = FASTAPI_VERSION

    license: Optional[License]
    year: int

    pre_commit: bool
    docker: bool

    database: Optional[Database]

    @root_validator(pre=True)
    def validate_project(cls, values: dict):
        pass

    class Config:
        use_enum_values = True
