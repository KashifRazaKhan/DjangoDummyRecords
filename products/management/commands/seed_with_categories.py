from django.core.management.base import BaseCommand
from products.models import Category, Product
from faker import Faker

fake = Faker()

class Command(BaseCommand):
    def handle(self, *args, **options):
        categories = []
        batch_size = 5

        for _ in range(10):
            categories.append(Category(name=fake.word()))

            if len(categories) == batch_size:
                Category.objects.bulk_create(categories)
                categories = []

        products = []
        batch_size = 100

        categories = list(Category.objects.all())

        for _ in range(1000):
            products.append(Product(name=fake.word(),
                                    price=fake.pydecimal(min_value=10000,
                                                         max_value=100000,
                                                         right_digits=2,
                                                         positive=True
                                                         ),
                                    category=fake.random_element(categories)
                                    ))

            if len(products) == batch_size:
                Product.objects.bulk_create(products)

        self.stdout.write(self.style.SUCCESS("One thousand dummy products inserted"))