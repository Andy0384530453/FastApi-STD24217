from pydantic import BaseModel
from datetime import date

class Booking(BaseModel):
    nom_client: str
    telephone: str
    email: str
    numero_chambre: int
    description: str
    date_reservation: date