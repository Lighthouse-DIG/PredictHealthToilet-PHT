from faker import Faker

from pht_api.domain.analytics.fields import BiomarkerId, PopulationDehydrationId

_faker = Faker()


class BiomarkerIdMother:
    @staticmethod
    def random() -> BiomarkerId:
        return BiomarkerId(_faker.uuid4())

    @staticmethod
    def create(value: str) -> BiomarkerId:
        return BiomarkerId(value)


class DehydrationStateStateMother:
    @staticmethod
    def random() -> int:
        return _faker.random.randint(0, 4)

    @staticmethod
    def create(value: int) -> int:
        return value


class PopulationDehydrationIdMother:
    @staticmethod
    def random() -> PopulationDehydrationId:
        return PopulationDehydrationId(_faker.uuid4())

    @staticmethod
    def create(value: str) -> PopulationDehydrationId:
        return PopulationDehydrationId(value)
