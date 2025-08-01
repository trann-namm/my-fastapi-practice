from fastapi import APIRouter
from src.api.books import main as books_router
from src.api.users import main as users_router
from src.api.rentals import main as rentals_router

router = APIRouter()

router.include_router(books_router.router, prefix="/books", tags=["Books"])
router.include_router(users_router.router, prefix="/users", tags=["Users"])
router.include_router(rentals_router.router, prefix="/rentals", tags=["Rentals"])
