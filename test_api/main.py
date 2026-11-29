from api_tester.specification import load_specification
""""
def main():
    specification = load_specification("example_api/openapi.yaml")
    print(specification)

if __name__ == "__main__":
    main()
"""
specification = load_specification("example_api/openapi.yaml")
print(specification.get("paths", {}))