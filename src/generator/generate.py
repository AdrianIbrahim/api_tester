from .equivalence_sort import generate_classes


class Tests:

    def __init__(self, parameter):
        self.parameter = parameter

    def make_test(self):
        response = generate_classes(self.parameter)
        return response

    @staticmethod
    def test_all(data):
        parameters = []

        if isinstance(data, dict):
            for key,value in data.items():
                if key == "parameters" and isinstance(value,list):
                    parameters.extend(value)
                parameters.extend(Tests.find_parameters(value))

        return parameters
    
    @staticmethod
    def find_parameters(data):
        parameters = []

        if isinstance(data, dict):
            for key, value in data.items():

                if key == "parameters" and isinstance(value, list):
                    parameters.extend(value)

                parameters.extend(Tests.find_parameters(value))

        elif isinstance(data, list):
            for item in data:
                parameters.extend(Tests.find_parameters(item))

        return parameters
    @staticmethod
    def extract_endpoints(specification):
        endpoints = {}

        for path, path_data in specification.get("paths", {}).items():

            for method, operation in path_data.items():

                if method.lower() not in (
                    "get", "post", "put", "patch", "delete"
                ):
                    continue

                parameters = path_data.get("parameters", []) + operation.get("parameters", [])

                endpoints[(method.upper(), path)] = {
                    "parameters": parameters
                }

        return endpoints