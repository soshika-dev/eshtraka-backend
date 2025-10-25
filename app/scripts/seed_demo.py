"""Seed the database with demo data.

This script inserts a set of categories, products, coupons and users into
the database.  It should be run once after migrations have been applied.
Note: this is for demonstration only and uses static sample data.
"""

from __future__ import annotations

import random
from datetime import datetime, timedelta

from faker import Faker

from app.config.container import Container
from app.config.settings import get_settings
from app.domain.entities.user import User, UserRole
from app.domain.entities.product import Product
from app.domain.value_objects.money import Money
from app.domain.value_objects.sku import SKU
from app.infrastructure.security.password_hasher import PasswordHasher


def seed_users(container: Container) -> None:
    faker = Faker()
    pwd_hasher = container.password_hasher
    # Admin
    admin = User(id=None, email="admin@example.com", phone=None, role=UserRole.ADMIN)
    container.user_repository.create(admin, pwd_hasher.hash_password("admin123"))
    # Staff
    for i in range(2):
        email = f"staff{i+1}@example.com"
        staff = User(id=None, email=email, phone=None, role=UserRole.STAFF)
        container.user_repository.create(staff, pwd_hasher.hash_password("staff123"))
    # Customers
    for i in range(5):
        email = f"customer{i+1}@example.com"
        cust = User(id=None, email=email, phone=None, role=UserRole.CUSTOMER)
        container.user_repository.create(cust, pwd_hasher.hash_password("customer123"))


def seed_categories(container: Container):
    # Hardcoded top-level categories
    categories = [
        ("phones", "Phones"),
        ("laptops", "Laptops"),
        ("accessories", "Accessories"),
        ("gaming", "Gaming"),
        ("smart-home", "Smart Home"),
        ("audio", "Audio"),
    ]
    with container.get_db() as session:
        from app.infrastructure.db.models.category_model import CategoryModel
        for slug, name in categories:
            session.add(CategoryModel(slug=slug, name=name))
        session.commit()


def seed_products(container: Container):
    faker = Faker()
    with container.get_db() as session:
        from app.infrastructure.db.models.product_model import ProductModel
        products = []
        for i in range(60):
            sku = f"SKU{i+1:05d}"
            slug = f"product-{i+1}"
            title = faker.word().title() + f" {i+1}"
            description = faker.sentence(nb_words=12)
            price_minor = random.randint(100_000, 5_000_000)
            currency = "IRR"
            stock_qty = random.randint(0, 50)
            attributes = {"color": random.choice(["red", "blue", "green"]), "size": random.choice(["S", "M", "L"])}
            products.append(
                ProductModel(
                    sku=sku,
                    slug=slug,
                    title=title,
                    description=description,
                    price_minor=price_minor,
                    currency=currency,
                    stock_qty=stock_qty,
                    attributes=attributes,
                )
            )
        session.bulk_save_objects(products)
        session.commit()


def seed_coupons(container: Container):
    with container.get_db() as session:
        from app.infrastructure.db.models.coupon_model import CouponModel
        now = datetime.utcnow()
        coupons = [
            CouponModel(code="WELCOME10", type="percent", value=10.0, starts_at=now - timedelta(days=1), ends_at=now + timedelta(days=30)),
            CouponModel(code="FLAT50000", type="fixed", value=50000.0, starts_at=now - timedelta(days=1), ends_at=now + timedelta(days=10), min_order_minor=200000),
            CouponModel(code="SUMMER20", type="percent", value=20.0, starts_at=now - timedelta(days=1), ends_at=now + timedelta(days=20), usage_limit=100),
        ]
        session.bulk_save_objects(coupons)
        session.commit()


def main():
    settings = get_settings()
    container = Container(settings)
    seed_users(container)
    seed_categories(container)
    seed_products(container)
    seed_coupons(container)
    print("Demo data seeded")


if __name__ == "__main__":
    main()
