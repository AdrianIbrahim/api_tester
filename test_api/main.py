from api_tester.specification import load_specification
from generator.generate import Tests
""""
def main():
    specification = load_specification("example_api/openapi.yaml")
    print(specification)

if __name__ == "__main__":
    main()
"""
specification = load_specification("example_api/openapi.yaml")
"""print(specification.get("paths", {}))"""
par = Tests.find_parameters(specification)
print(par)
