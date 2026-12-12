from src.validator.specification_validator import validate_specification, resolve_reference, validate_references
from src.api_tester.specification import load_specification

api_spec = load_specification("example_api/openapi_valid.json")
def test_validate_specification():
    errors = validate_specification(api_spec)
    assert len(errors) == 0, f"Specification validation failed with errors: {errors}"

"""def test_resolve_reference():
    reference = "$ref"
    result = resolve_reference(api_spec, reference)
    assert result is not None, f"Failed to resolve reference: {reference}"
    """