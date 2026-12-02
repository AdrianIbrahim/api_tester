
def validate_specification(specification: dict) -> list:
    """
    Validates the given data against the provided specification.

    Args:
        specification (dict): The specification to validate against.

    Returns:
        list: A list of validation errors, or an empty list if the specification is valid.
    """
    if not isinstance(specification, dict):
        return ["Specification must be a dictionary"]
    errors = []
        
    errors.extend(required_structured_validator(specification))
    errors.extend(optional_structured_validator(specification))
    errors.extend(paths_structured_validator(specification))
    errors.extend(info_structured_validator(specification))
    errors.extend(validate_references(find_references(specification),specification))
    errors.extend(http_method_validator(specification))
    errors.extend(operations_structured_validator(specification))
    return errors

def required_structured_validator(specification: dict) -> list:
    """
    Validates the given data against the provided specification.

    Args:
        specification (dict): The specification to validate against.

    Returns:
        list: A list of validation errors, or an empty list if the specification is valid.
    """
    errors = []
    required_fields = {"openapi": str, "info": dict, "paths": dict}
    for field, field_type in required_fields.items():
        if field not in specification:
            errors.append(f"Missing required field: {field}")
        elif not isinstance(specification[field], field_type):
            errors.append(f"Field '{field}' must be of type {field_type.__name__}")
        elif field == "info":
            for info_field in ["title", "version"]:
                if info_field not in specification.get("info", {}):
                    errors.append(f"Missing required field: info.{info_field}")
                elif not isinstance(specification["info"][info_field], str):
                    errors.append(f"Field 'info.{info_field}' must be of type str")
        elif field == "openapi":
            supported_versions = ["3.0.0", "3.0.1", "3.0.2","3.0.3"]
            if specification["openapi"] not in supported_versions:
                errors.append(f"Unsupported OpenAPI version: {specification['openapi']}. Supported versions are: {', '.join(supported_versions)}")

    return errors

def optional_structured_validator(specification: dict) -> list:
   optional_fields = {
        "servers": list,
        "components": dict,
        "security": list,
        "tags": list,
        "externalDocs": dict,
        }
   errors = []
   for field, field_type in optional_fields.items():
         if field in specification and not isinstance(specification[field], field_type):
            errors.append(f"Field '{field}' must be of type {field_type.__name__}")
   return errors

def paths_structured_validator(specification: dict) -> list:
    errors = []
    paths = specification.get("paths", {})

    if not isinstance(paths, dict):
        errors.append("Field 'paths' must be a dictionary")
        return errors
    for path, path_data in paths.items():
        if not isinstance(path, str):
            errors.append(f"Path '{path}' must be a string")
        elif not path.startswith("/") :
            errors.append(f"Path '{path}' must start with a '/' ")
        elif not isinstance(path_data, dict):
            errors.append(f"Path data for '{path}' must be a dictionary")
        
    return errors
def info_structured_validator(specification: dict) -> list:
    errors = []
    allowed_fields = {
    "title": str,
    "version": str,
    "description": str,
    "termsOfService": str,
    "contact": dict,
    "license": dict,
    "summary": str
}
    info = specification.get("info", {})

    if not isinstance(info, dict):
     return errors
    for field in info:
        if field not in allowed_fields and not field.startswith("x-"):
            errors.append(f"Field 'info.{field}' is not allowed")
        elif field in allowed_fields and not isinstance(specification["info"][field], allowed_fields[field]):
            errors.append(f"Field 'info.{field}' must be of type {allowed_fields[field].__name__}")
        elif field.startswith("x-") and not isinstance(specification["info"][field], (str, int, float, bool, list, dict)):
            errors.append(f"Field 'info.{field}' must be a valid OpenAPI extension type")

    return errors

def resolve_reference(specification, reference):
    index = 0
    
    if not isinstance(reference,str):
        return False
    if not reference.startswith("#/"):
        return False
    attributes = reference.lstrip("#/").split("/")

    def traverse(spec, index):
          if index == len(attributes):
                  return True
          if isinstance(spec, dict) and attributes[index] in spec:
            return traverse(spec[attributes[index]], index + 1)
          elif isinstance(spec, list):
            try:
                idx = int(attributes[index])
                if 0 <= idx < len(spec):
                    return traverse(spec[idx], index + 1)
            except ValueError:
                return False
          return False
    return traverse(specification, 0)

def find_references(specification):
    references = []

    if isinstance(specification, dict):
        for key, value in specification.items():
            if key == "$ref":
                references.append(value)
            else:
                references.extend(find_references(value))

    elif isinstance(specification, list):
        for item in specification:
            references.extend(find_references(item))

    return references

def validate_references(references, specification) -> list:
    errors = []
    for ref in references:
        if not resolve_reference(specification, ref):
            errors.append(f"Reference '{ref}' could not be resolved")
    return errors

def http_method_validator(specification):
    errors = []
    http_methods = {
    "get", "post", "put", "delete",
    "options", "head", "patch", "trace"
}
    allowed_path_fields = {
        "$ref", "summary", "description",
        "servers", "parameters"
    }
    paths = specification.get("paths", {})

    if not isinstance(paths, dict):
          errors.append("Field 'paths' must be a dictionary")
          return errors
    for path, path_data in paths.items():
        if not isinstance(path_data, dict):
            continue
        for field in path_data:
            if field  in http_methods:
                continue
            if field in allowed_path_fields or field.startswith("x-"):
                continue
            errors.append(
                f"Invalid HTTP method or path field '{field}' in path '{path}'"
            )

    return errors

def operations_structured_validator(specification):
    errors = []

    http_methods = {
        "get", "post", "put", "delete",
        "options", "head", "patch", "trace"
    }
    paths = specification.get("paths", {})
    
    if not isinstance(paths, dict):
         errors.append("Field 'paths' must be a dictionary")
         return errors

    for path, path_data in paths.items():
        if not isinstance(path_data, dict):
            continue

        for method, operation in path_data.items():

            if method not in http_methods:
                continue

            if not isinstance(operation, dict):
                errors.append(
                    f"Operation '{method}' in path '{path}' must be a dictionary"
                )
                continue
            if "responses" not in operation:
                errors.append(...)
                continue

            if not isinstance(operation["responses"], dict):
                errors.append(...)
                continue

            if not operation["responses"]:
                errors.append(...)
                continue
            for status_code, response in operation["responses"].items():
                if not isinstance(response, dict):
                    errors.append(
                        f"Response '{status_code}' in operation '{method}' in path '{path}' must be a dictionary"
                    )
                    continue

                if "description" not in response:
                    errors.append(
                        f"Response '{status_code}' in operation '{method}' in path '{path}' is missing required field 'description'"
                    )
                elif not isinstance(response["description"], str):
                    errors.append(
                        f"Description of response '{status_code}' must be a string"
                    )

    return errors 