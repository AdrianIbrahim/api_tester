from generator.pairwise import pairwise


def test_pairwise():
    specification = {
        "openapi": "3.0.3",
        "info": {
            "title": "Test API",
            "version": "1.0.0"
        },
        "paths": {
            "/users": {
                "get": {
                    "parameters": [
                        {
                            "name": "age",
                            "in": "query",
                            "schema": {
                                "type": "integer",
                                "minimum": 18,
                                "maximum": 30
                            }
                        },
                        {
                            "name": "adult",
                            "in": "query",
                            "schema": {
                                "type": "boolean"
                            }
                        },
                        {
                            "name": "has_license",
                            "in": "query",
                            "schema": {
                                "type": "boolean"
                            }
                        }
                    ],
                    "responses": {
                        "200": {
                            "description": "OK"
                        }
                    }
                }
            }
        }
    }

    result = pairwise(specification)

    for pair, combinations in result.items():
        print(f"\nPair: {pair}")

        for combination in combinations:
            print(combination)