from dataclasses import dataclass
from datetime import datetime


@dataclass
class CategoryCreated:
    category_id: str
    timestamp: datetime
    name: str
    description: str
    is_active: bool


@dataclass
class CategoryUpdated:
    category_id: str
    timestamp: datetime
    old_name: str
    old_description: str
    new_name: str
    new_description: str


@dataclass
class CategoryActivated:
    category_id: str
    timestamp: datetime


@dataclass
class CategoryDeactivated:
    category_id: str
    timestamp: datetime
