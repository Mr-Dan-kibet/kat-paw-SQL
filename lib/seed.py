# lib/models/seed.py
from datetime import date
from main import Session
from models.breeds import Breed
from models.cats import Cat
from models.owners import Owner
from models.adoptions import Adoption

session = Session()

#  BREEDS 
breed1 = Breed(name="Siamese")
breed2 = Breed(name="Persian")
breed3 = Breed(name="Maine Coon")
session.add_all([breed1, breed2, breed3])
session.commit()

#  CATS 
cat1 = Cat(cat_name="Luna", gender="Female", date_of_birth=date(2021, 5, 10), breed=breed1)
cat2 = Cat(cat_name="Simba", gender="Male", date_of_birth=date(2020, 7, 3), breed=breed2)
cat3 = Cat(cat_name="Milo", gender="Male", date_of_birth=date(2022, 3, 15), breed=breed3)
session.add_all([cat1, cat2, cat3])
session.commit()

# OWNERS
owner1 = Owner(
    owner_name="John Doe",
    date_of_birth=date(1990, 4, 12),
    family_type="Single",
    family_size=1,
    residence="Nairobi"
)

owner2 = Owner(
    owner_name="Mary Tanui",
    date_of_birth=date(1985, 9, 25),
    family_type="Family",
    family_size=4,
    residence="Eldoret"
)

session.add_all([owner1, owner2])
session.commit()

# ADOPTIONS
adoption1 = Adoption(
    cat=cat1,
    owner=owner1,
    date_adopted=date(2024, 1, 15),
    status="Adopted"
)

adoption2 = Adoption(
    cat=cat3,
    owner=owner2,
    date_adopted=date(2024, 2, 3),
    status="Repossed by agency"
)

session.add_all([adoption1, adoption2])
session.commit()
# Good practice for ending all sessions
session.close() 
