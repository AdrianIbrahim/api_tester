
from .generate import Tests
from .equivalence_sort import generate_classes
def pairwise(endpoint):
    """
    Generate all pairwise combinations of the given elements.

    Args:
        endpoint (dict): A dictionary of endpoints and methods(GET,POST,PUT,DELETE) to generate pairwise combinations from.

    Returns:
        It should generate all relevant pairwise combinations of the elements in the input dictionary.
        
    """
    if not isinstance(endpoint, dict):
        raise ValueError("Input must be a dictionary.")
    endpoints = Tests.extract_endpoints(endpoint)
    tests = {}
    pairwise_combinations = {}
    for path_method, operation in endpoints.items():
        parameters = operation.get("parameters", [])

        tests[path_method] = {}
        if len(parameters) == 0:
                continue
        for parameter in operation.get("parameters", []):
                name = parameter.get("name")
                schema = parameter.get("schema")
                tests[(path_method)][name] = generate_classes(schema)

    uncovered_pairs = generate_pairs(tests)
    return  

   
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
            first_values = parameters.get(first_param)
            second_values = parameters.get(second_param)
            for first_value in first_values:
                for second_value in second_values:
                     combinations.setdefault(pair_key, []).append((first_value, second_value))
    return combinations

def greedy_alg(uncovered_pairs):
    test_cases = []

    while uncovered_pairs:
        max_ammount = len(uncovered_pairs)

        pairkey = next(iter(uncovered_pairs))
        combination = uncovered_pairs[pairkey][0]

        test_case = {}
        _, best_covered = evaluate({},pairkey,combination,uncovered_pairs)

        update_coverage(uncovered_pairs, best_covered)
        insert(test_case, pairkey, combination)

        while True:
            best_pair = None
            best_pairkey = None
            best_score = -1
            best_covered = {}

            for next_pairkey, next_combinations in uncovered_pairs.items():
                _, first_param, second_param = next_pairkey

                if first_param in test_case and second_param in test_case:
                    continue

                for next_combination in next_combinations:
                    score, covered_pairs = evaluate(
                        test_case, next_pairkey, next_combination, uncovered_pairs
                    )

                    if score > best_score:
                        best_score = score
                        best_pair = next_combination
                        best_pairkey = next_pairkey
                        best_covered = covered_pairs

                    if best_score == max_ammount:
                        break

                if best_score == max_ammount:
                    break

            if best_score <= 0:
                break

            insert(test_case, best_pairkey, best_pair)
            update_coverage(uncovered_pairs, best_covered)
            max_ammount = len(uncovered_pairs)
        test_cases.append(test_case)

    return test_cases


def can_insert(test_case, pairkey,combination):
    _, first_param, second_param = pairkey
    first_value, second_value = combination
        

    if first_param in test_case:
         if test_case[first_param] != first_value:
              return False

    if second_param in test_case:
         if test_case[second_param] != second_value:
              return False
    return True
              


def insert(test_case, pairkey,combination): 
    _, first_param, second_param = pairkey
    first_value, second_value = combination

    test_case[first_param] = first_value
    test_case[second_param]= second_value

def evaluate(test_case,pairkey,combination,uncovered_pairs):
    if not can_insert(test_case, pairkey,combination):
          return -1,{}
    temp = test_case.copy()
    covered_pairs = {}
    insert(temp,pairkey,combination)
    score = 0

    for current_pairkey, vals in uncovered_pairs.items():
         _, first_param, second_param = current_pairkey

         for first_val, second_val in vals:
                if first_param not in temp or second_param not in temp:
                     continue #maybe break?
                if temp[first_param] == first_val and temp[second_param] == second_val :
                    covered_pairs.setdefault(current_pairkey,[]).append((first_val,second_val))
                    score +=1
                    break
    return score, covered_pairs

def update_coverage( uncovered_pairs, covered_pairs):
        for  pairkey, combinations in covered_pairs.items():
             if pairkey not in uncovered_pairs:
                 continue
             for combination in combinations:
                  if combination in uncovered_pairs[pairkey]:
                        uncovered_pairs[pairkey].remove(combination)


             if not uncovered_pairs[pairkey]:
                del uncovered_pairs[pairkey]