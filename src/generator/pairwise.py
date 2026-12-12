def pairwise_combinations(elements):
    """
    Generate all pairwise combinations of the given elements.

    Args:
        elements (list): A list of elements to generate pairwise combinations from.

    Returns:
        list: A list of tuples, each containing a pairwise combination of elements.
        It should generate all relevant pairwise combinations of the elements in the input list.
        
    """
    if not isinstance(elements, list):
        raise ValueError("Input must be a list.")
    
    combinations = []
    for i in range(len(elements)):
        for j in range(i + 1, len(elements)):
            combinations.append((elements[i], elements[j]))