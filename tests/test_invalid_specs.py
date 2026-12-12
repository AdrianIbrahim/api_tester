
import pytest
import yaml

from src.validator.specification_validator import validate_specification


@pytest.mark.parametrize("number", range(1, 13))
def test_invalid_specifications(number):
    filename = f"example_api/invalid_{number:02d}.yaml"

    with open(filename, encoding="utf-8") as file:
        specification = yaml.safe_load(file)

    errors = validate_specification(specification)

    assert len(errors) >= 1, (
        f"Invalid specification {filename} passed validation!"
    )
