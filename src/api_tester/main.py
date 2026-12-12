from specification import load_specification
from parser import extract_info

def main():
    specification = load_specification("example_api/openapi.yaml")
    extracted_info = extract_info(specification)
    print(specification.get("components", {}).get("requestBodies", {}))
    if __name__ == "__main__":
        main()

specification = load_specification("example_api/openapi.json")

