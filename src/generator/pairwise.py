from generate import Tests
from equivalence_sort import generate_classes
def pairwise(endpoint):
    """
    Generate all pairwise combinations of the given elements.

    Args:
        endpoint (dict): A dictionary of endpoints to generate pairwise combinations from.

    Returns:
        list: A list of tuples, each containing a pairwise combination of elements.
        It should generate all relevant pairwise combinations of the elements in the input dictionary.
        
    """
    if not isinstance(endpoint, dict):
        raise ValueError("Input must be a dictionary.")
    endpoints = Tests.extract_endpoints(endpoint)
    tests = {}
    for path, path_data in endpoints.items():
        for method, operation in path_data.items():

            tests[(method, path)] = {}

            for parameter in operation.get("parameters", []):
                name = parameter.get("name")
                schema = parameter.get("schema")
                tests[(method, path)][name] = generate_classes(schema)

   
def generate_pairs(tests):
    if not isinstance(tests, dict):
        raise ValueError("Input must be a dictionary.")

    pair_names = {}
    combinations = {}

    for endpoint, parameters in tests.items():

        names = list(parameters.keys())

        for i, first in enumerate(names):
            for second in names[i + 1:]:
                pair_names.setdefault(endpoint, []).append((first, second))
    for endpoint, pairs in pair_names.items():
        for first_param, second_param in pairs:
            pair_key = (endpoint, first_param, second_param)
            parameters = tests[endpoint]
            first_values = parameters.get(first_param, [])
            second_values = parameters.get(second_param, [])
            for first_value in first_values:
                for second_value in second_values:
                     combinations.setdefault(pair_key, []).append((first_value, second_value))
    return combinations