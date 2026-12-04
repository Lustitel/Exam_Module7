from random import randint
from models.base_models import ReviewCreate
from utils.data_generator import DataGenerator

def generate_review(**kwargs) -> ReviewCreate:
    data = {
        "rating": randint(1, 5),
        "text": DataGenerator.generate_review(),
    }
    data.update(kwargs)
    return ReviewCreate(**data)