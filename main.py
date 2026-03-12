
from fastapi import FastAPI, HTTPException
from typing import List
from models import Booking

app = FastAPI()

bookings: List[Booking] = []

@app.get("/booking", response_model=List[Booking])
def get_bookings():
    return bookings

@app.post("/booking", response_model=List[Booking])
def create_booking(new_booking: Booking):
    for booking in bookings:
        if (booking.numero_chambre == new_booking.numero_chambre and
                booking.date_reservation == new_booking.date_reservation):
            raise HTTPException(
                status_code=400,
                detail=f"Chambre {new_booking.numero_chambre} déjà réservée pour {new_booking.date_reservation}"
            )
    bookings.append(new_booking)
    return bookings