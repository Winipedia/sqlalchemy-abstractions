"""Test module."""

from sqlalchemy.orm import Mapped, mapped_column

from sqlalchemy_abstractions.models import (
    AutoTableNameModel,
    DeclarativeDataclassModel,
    IdModel,
    Model,
    TableNameIdModel,
)


class TestAutoTableNameModel:
    """Test class."""

    def test___tablename__(self) -> None:
        """Test method."""

        class CustomerProfile(AutoTableNameModel):
            id: Mapped[int] = mapped_column(primary_key=True)

        assert CustomerProfile.__tablename__ == "customer_profile"


class TestDeclarativeDataclassModel:
    """Test class."""

    def test_declarative_dataclass_model(self) -> None:
        """Test method."""

        class User(DeclarativeDataclassModel):
            __tablename__ = "user"

            id: Mapped[int] = mapped_column(init=False, primary_key=True)
            name: Mapped[str]

        user = User(name="Alice")

        assert user.name == "Alice"


class TestIdModel:
    """Test class."""

    def test_id_is_excluded_from_constructor(self) -> None:
        """Test method."""

        class Product(IdModel):
            __tablename__ = "product"

            name: Mapped[str]

        product = Product(name="Book")

        assert product.id is None


class TestModel:
    """Test class."""

    def test_standard_model_behavior(self) -> None:
        """Test method."""

        class Order(Model):
            pass

        order = Order()

        assert Order.__tablename__ == "order"
        assert order.id is None


class TestTableNameIdModel:
    """Test class."""

    def test_table_name_and_id(self) -> None:
        """Test method."""

        class AuditEntry(TableNameIdModel):
            pass

        entry = AuditEntry()

        assert AuditEntry.__tablename__ == "audit_entry"
        assert entry.id is None
