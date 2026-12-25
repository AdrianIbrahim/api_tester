from src.generator.equivalence_sort import generate_classes
def test_integer_boundaries():
    parameter = {
        "type": "integer",
        "minimum": 5,
        "maximum": 10
    }

    result = generate_classes(parameter)

    assert any(x["value"] == 7 and x["valid"] for x in result)
    assert any(x["value"] == 4 and not x["valid"] for x in result)
    assert any(x["value"] == 11 and not x["valid"] for x in result)
    assert any(x["value"] == 5 and x["valid"] for x in result)
    assert any(x["value"] == 10 and x["valid"] for x in result)
    assert any(x["value"] == "abc" and not x["valid"] for x in result)


def test_integer_only_minimum():
    parameter = {
        "type": "integer",
        "minimum": 5
    }

    result = generate_classes(parameter)

    assert any(x["value"] == 6 and x["valid"] for x in result)
    assert any(x["value"] == 4 and not x["valid"] for x in result)
    assert any(x["value"] == 5 and x["valid"] for x in result)
    assert any(x["value"] == "abc" and not x["valid"] for x in result)  

def test_integer_only_maximum():
    parameter = {
        "type": "integer",
        "maximum": 10
    }

    result = generate_classes(parameter)

    assert any(x["value"] == 9 and x["valid"] for x in result)
    assert any(x["value"] == 11 and not x["valid"] for x in result)
    assert any(x["value"] == 10 and x["valid"] for x in result)
    assert any(x["value"] == "abc" and not x["valid"] for x in result)

def test_integer_no_boundaries():
    parameter = {
        "type": "integer"
    }

    result = generate_classes(parameter)

    assert any(x["value"] == 5 and x["valid"] for x in result)
    assert any(x["value"] == "abc" and not x["valid"] for x in result)

def test_string_boundaries():
    parameter = {
        "type": "string",
        "minLength": 2,
        "maxLength": 5
    }

    result = generate_classes(parameter)

    assert any(x["value"] == "aaa" and x["valid"] for x in result)
    assert any(x["value"] == "a" and not x["valid"] for x in result)
    assert any(x["value"] == "aaaaaa" and not x["valid"] for x in result)
    assert any(x["value"] == 123 and not x["valid"] for x in result)

def test_string_only_minLength():
    parameter = {
        "type": "string",
        "minLength": 3
    }

    result = generate_classes(parameter)

    assert any(x["value"] == "aaaa" and x["valid"] for x in result)
    assert any(x["value"] == "aa" and not x["valid"] for x in result)
    assert any(x["value"] == 123 and not x["valid"] for x in result)

def test_string_only_maxLength():
    parameter = {
        "type": "string",
        "maxLength": 4
    }

    result = generate_classes(parameter)

    assert any(x["value"] == "aa" and x["valid"] for x in result)
    assert any(x["value"] == "aaaaa" and not x["valid"] for x in result)
    assert any(x["value"] == 123 and not x["valid"] for x in result)

def test_string_no_boundaries():
    parameter = {
        "type": "string"
    }

    result = generate_classes(parameter)

    assert any(x["value"] == "abcdef" and x["valid"] for x in result)
    assert any(x["value"] == 123 and not x["valid"] for x in result)

def test_boolean():
    parameter = {
        "type": "boolean"
    }
    result = generate_classes(parameter)
    print(result)
"""
    assert any(x["value"] == True and x["valid"] for x in result)
    assert any(x["value"] == False and x["valid"] for x in result)
    assert any(x["value"] == 123 and not x["valid"] for x in result)
    assert any(x["value"] == 1.5 and not x["valid"] for x in result)
    assert any(x["value"] == "True" and not x["valid"] for x in result)
    """