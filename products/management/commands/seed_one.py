from django.core.management.base import BaseCommand
from products.models import Product
from faker import Faker

fake = Faker()


class Command(BaseCommand):
    def handle(self, *args, **options):

            ###### SIMPLE CREATION ######
        # for _ in range(10):
        #     Product.objects.get_or_create(
        #         name=fake.word(),
        #         price=fake.pydecimal(min_value=10000, max_value=100000, right_digits=2, positive=True)
        #     )


            ###### BULK CREATION ######

        # products = []
        # for _ in range(10):
        #     products.append(Product(
        #         name=fake.word(),
        #         price=fake.random_int(min=10, max=500)
        #     ))
        #
        # Product.objects.bulk_create(products, batch_size=50)



            ###### BULK CREATION WITH BATCH PROCESSING ######

            batch_size = 5000
            records = []

            for i in range(1_000_000):
                records.append(Product(
                    name=fake.word(),
                    price=fake.random_int(min=10, max=500)
                ))

                if len(records) == batch_size:
                    Product.objects.bulk_create(records)
                    records = []

            # insert remaining
            if records:
                Product.objects.bulk_create(records)

            self.stdout.write(self.style.SUCCESS("Ten thousand dummy records inserted"))
