from dataclasses import dataclass, field
from datetime import datetime
import uuid
from events.category_events import (
    CategoryCreated,
    CategoryUpdated,
    CategoryActivated,
    CategoryDeactivated
)


@dataclass
class Category:
    name: str
    description: str = ""
    is_active: bool = True
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    events: list = field(default_factory=list, init=False)

    def __post_init__(self):
        # Dispara evento de criação ao instanciar
        self.events.append(
            CategoryCreated(
                category_id=self.id,
                timestamp=datetime.now(),
                name=self.name,
                description=self.description,
                is_active=self.is_active,
            )
        )

    # --------- SERIALIZAÇÃO ---------
    def to_dict(self) -> dict:
        return {
            "class_name": self.__class__.__name__,
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "is_active": self.is_active,
        }

    @classmethod
    def from_dict(cls, data: dict):
        # Reconstrói a entidade a partir de um dicionário
        return cls(
            id=data.get("id"),
            name=data.get("name", ""),
            description=data.get("description", ""),
            is_active=data.get("is_active", True),
        )

    # --------- EVENTOS DE DOMÍNIO ---------
    def update(self, name: str | None = None, description: str | None = None):
        old_name, old_desc = self.name, self.description
        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        self.events.append(
            CategoryUpdated(
                category_id=self.id,
                timestamp=datetime.now(),
                old_name=old_name,
                old_description=old_desc,
                new_name=self.name,
                new_description=self.description,
            )
        )

    def activate(self):
        self.is_active = True
        self.events.append(CategoryActivated(self.id, datetime.now()))

    def deactivate(self):
        self.is_active = False
        self.events.append(CategoryDeactivated(self.id, datetime.now()))
