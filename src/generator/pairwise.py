def pairwise_combinations(endpoint):
    """
    Generate all pairwise combinations of the given elements.

    Args:
        endpoint (list): A list of elements to generate pairwise combinations from.

    Returns:
        list: A list of tuples, each containing a pairwise combination of elements.
        It should generate all relevant pairwise combinations of the elements in the input list.
        
    """
    if not isinstance(endpoint, list):
        raise ValueError("Input must be a list.")
    for parameter, value in endpoint.items():
        parameter = parameter.get("name",value.get("type") )
        parameters.append(parameter)
    
    combinations = []

    for i in range(len(endpoint)):
        for j in range(i + 1, len(endpoint)):
            combinations.append((endpoint[i], endpoint[j]))

    return combinations
