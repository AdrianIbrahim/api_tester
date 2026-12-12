
from dataclasses import field
from email import errors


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
    errors.extend(servers_structured_validator(specification))
    errors.extend(components_structured_validator(specification))
    errors.extend(parameters_structured_validator(specification))
    errors.extend(request_body_structured_validator(specification))
    errors.extend(responses_structured_validator(specification))
    errors.extend(examples_structured_validator(specification))
    errors.extend(headers_structured_validator(specification))
    errors.extend(securitySchemes_structured_validator(specification))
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
                errors.append(f"Operation '{method}' in path '{path}' is missing required field 'responses'")
                continue

            if not isinstance(operation["responses"], dict):
                errors.append(f"Responses in operation '{method}' in path '{path}' must be a dictionary")
                continue

            if not operation["responses"]:
                errors.append(f"Operation '{method}' in path '{path}' has no responses")
                continue
            for status_code, response in operation["responses"].items():
                if not isinstance(response, dict):
                    errors.append(
                        f"Response '{status_code}' in operation '{method}' in path '{path}' must be a dictionary"
                    )
                    continue

                if "$ref" in response:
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

def servers_structured_validator(specification):
    errors =[]
    servers = specification.get("servers",[])

    if servers is None:
        return errors
    elif not isinstance(servers, list):
        errors.append("Field 'servers' must be a list")
        return errors
    for server in servers:
        if not isinstance(server, dict):
            errors.append("Each server must be a dictionary")
            continue
        if "url" not in server:
            errors.append("Server must have a 'url' field")
        elif not isinstance(server["url"], str):
            errors.append("Server 'url' field must be a string")
    return errors

def schemas_structured_validator(schema):
    errors = []
    required_fields = []
    property_fields = []

    allowed_types = (
        "string", "number", "integer", "boolean", "array", "object"
    )

    if not isinstance(schema, dict):
        return ["Schema must be a dictionary"]

    for field, value in schema.items():

        if field == "type":
            if not isinstance(value, str) or value not in allowed_types:
                errors.append("Schema field 'type' must be one of the allowed types")

        elif field in ("description", "format"):
            if not isinstance(value, str):
                errors.append(f"Schema field '{field}' must be a string")

        elif field in ("nullable", "readOnly", "writeOnly", "deprecated"):
            if not isinstance(value, bool):
                errors.append(f"Schema field '{field}' must be a boolean")

        elif field == "required":
            if not isinstance(value, list):
                errors.append("Schema field 'required' must be a list")
            else:
                for required_field in value:
                    if not isinstance(required_field, str):
                        errors.append("Required fields must be strings")
                    else:
                        required_fields.append(required_field)

        elif field == "properties":
            if not isinstance(value, dict):
                errors.append("Schema field 'properties' must be a dictionary")
            else:
                for prop, prop_value in value.items():
                    property_fields.append(prop)
                    errors.extend(schemas_structured_validator(prop_value))

        elif field.startswith("x-") or field == "$ref":
            pass

        else:
            errors.append(f"Schema field '{field}' is not allowed or has an invalid type")

    for required_field in required_fields:
        if property_fields and required_field not in property_fields:
            errors.append(
                f"Required field '{required_field}' is not defined in properties"
            )

    return errors

def components_structured_validator(specification):
    errors = []
    optional_fields = {
        "schemas": dict,
        "responses": dict,
        "parameters": dict,
        "examples": dict,
        "requestBodies": dict,
        "headers": dict,
        "securitySchemes": dict,
        "links": dict,
        "callbacks": dict
    }
    if "components" not in specification:
        return errors
    elif not isinstance(specification["components"], dict):
        errors.append("Field 'components' must be a dictionary")
        return errors
    for field, value in specification["components"].items():
        if field not in optional_fields and not field.startswith("x-"):
            errors.append(f"Field 'components.{field}' is not allowed")
        elif not isinstance(value, optional_fields[field]):
            errors.append(f"Field 'components.{field}' must be of type {optional_fields[field].__name__}")   
        elif field == "schemas":
            for schema_name, schema_value in value.items():
                if not isinstance(schema_name, str):
                  errors.extend(schemas_structured_validator(schema_value))
    return errors

def parameters_structured_validator(specification):
    errors = []
    required_fields = {"name": str, "in": str, "schema": dict}

    if "components" not in specification or "parameters" not in specification["components"]:
        return errors
    for parameter, val in specification["components"].get("parameters", {}).items():
        if not isinstance(parameter, str):
            errors.append(f"Parameter '{parameter}' must be a string")
            continue
        elif not isinstance(val, dict):
            errors.append(f"Parameter '{parameter}' must be a dictionary")
            continue
        elif "name" not in val:
            errors.append(f"Parameter '{parameter}' is missing required field 'name'")
            continue
        elif not isinstance(val["name"], str):
            errors.append(f"Field 'components.parameters.{parameter}.name' must be a string")
            continue
        allowed_locations = ["query", "header", "path", "cookie"]

        if "in" in val and val["in"] not in allowed_locations:
            errors.append(
        f"Parameter '{parameter}' has invalid 'in' value: {val['in']}"
    )
        for field, field_type in required_fields.items():
            if field not in val:
                errors.append(f"Parameter '{parameter}' is missing required field '{field}'")
            elif not isinstance(val[field], field_type):
                errors.append(f"Field 'components.parameters.{parameter}.{field}' must be of type {field_type.__name__}")
    return errors

def request_body_structured_validator(specification):
    errors = []

    if "components" not in specification or "requestBodies" not in specification["components"]:
        return errors
    request_bodies = specification["components"]["requestBodies"]
    if not isinstance(request_bodies, dict):
        errors.append("Field 'components.requestBodies' must be a dictionary")
        return errors
    for definition, val in request_bodies.items():
        if not isinstance(definition, str):
            errors.append(f"Request body '{definition}' must be a string")
            continue
        elif not isinstance(val, dict):
            errors.append(f"Request body '{definition}' must be a dictionary")
            continue
        elif "content" not in val:
            errors.append(f"Request body '{definition}' is missing required field 'content'")
            continue
        elif not isinstance(val["content"], dict):
            errors.append(f"Field 'components.requestBodies.{definition}.content' must be a dictionary")
            continue
        elif val["content"] == {}:
            errors.append(f"Request body '{definition}' has no content")
            continue
        elif "required" in val and not isinstance(val["required"], bool):
            errors.append(f"Field 'components.requestBodies.{definition}.required' must be a boolean")
            continue
        for media_type, media_val in val["content"].items():
            if not isinstance(media_val,dict):
                errors.append(f"Media type '{media_type}' in request body '{definition}' must be a dictionary")
                continue
            elif "schema" in media_val and not isinstance(media_val["schema"], dict):
                errors.append(f"Field 'components.requestBodies.{definition}.content.{media_type}.schema' must be a dictionary")
                continue
            elif "description" in media_val and not isinstance(media_val["description"], str):
                errors.append(f"Field 'components.requestBodies.{definition}.content.{media_type}.description' must be a string")
                continue
    return errors

def responses_structured_validator(specification):
    errors = []
    optional_fields = {
    "headers": dict,
    "content": dict,
    "links": dict
}
    responses = specification.get("components", {}).get("responses", {})
    if responses is None:
        return errors
    elif not isinstance(responses, dict):
        errors.append("Field 'components.responses' must be a dictionary")
        return errors
    for response, val in responses.items():
        if not isinstance(response, str):
            errors.append(f"Response '{response}' must be a string")
            continue
        elif not isinstance(val, dict):
            errors.append(f"Response '{response}' must be a dictionary")
            continue
        elif "description" not in val:
            errors.append(f"Response '{response}' is missing required field 'description'")
            continue
        elif not isinstance(val["description"], str):
            errors.append(f"Field 'components.responses.{response}.description' must be a string")
        for field, field_type in optional_fields.items():
            if field in val and not isinstance(val[field], field_type):
                errors.append(f"Field 'components.responses.{response}.{field}' must be a {field_type.__name__}")
    return errors

def examples_structured_validator(specification):
    errors = []

    optional_fields = {
        "summary": str,
        "description": str,
        "externalValue": str
    }

    examples = specification.get("components", {}).get("examples", {})

    if not isinstance(examples, dict):
        errors.append("Field 'components.examples' must be a dictionary")
        return errors

    for example, val in examples.items():
        if not isinstance(example, str):
            errors.append(f"Example '{example}' must be a string")
            continue
        elif not isinstance(val, dict):
            errors.append(f"Example '{example}' must be a dictionary")
            continue

        for field, field_type in optional_fields.items():
            if field in val and not isinstance(val[field], field_type):
                errors.append(
                    f"Field 'components.examples.{example}.{field}' "
                    f"must be a {field_type.__name__}"
                )

        if "value" not in val and "externalValue" not in val:
            errors.append(
                f"Example '{example}' must contain either 'value' or 'externalValue'"
            )

    return errors

def headers_structured_validator(specification):
    errors = []
    optional_fields = {
        "description": str,
        "required": bool,
        "deprecated": bool,
        "allowEmptyValue": bool,
        "style": str,
        "explode": bool,
        "allowReserved": bool,
        "schema": dict,
        "example": (str, int, float, bool, list, dict),
        "examples": dict,
        "content": dict
    }
    if specification.get("components") is None or specification["components"].get("headers") is None:
        return errors
    headers = specification.get("components", {}).get("headers", {})
    if not isinstance(headers, dict):
                errors.append("Field 'components.headers' must be a dictionary")
                return errors
    for header, val in headers.items():
        if not isinstance(header, str):
            errors.append(f"Header '{header}' must be a string")
            continue
        elif not isinstance(val, dict):
            errors.append(f"Header '{header}' must be a dictionary")
            continue
        for field, field_type in optional_fields.items():
            if field in val and not isinstance(val[field], field_type):
                errors.append(f"Field 'components.headers.{header}.{field}' must be a {field_type.__name__}")
    return errors

def securitySchemes_structured_validator(specification):
    errors = []
    security_schemes = specification.get("components", {}).get("securitySchemes", {})
    if not isinstance(security_schemes, dict):
        errors.append("Field 'components.securitySchemes' must be a dictionary")
        return errors
    for scheme, val in security_schemes.items():
        if not isinstance(scheme, str):
            errors.append(f"Security scheme '{scheme}' must be a string")
            continue
        elif not isinstance(val, dict):
            errors.append(f"Security scheme '{scheme}' must be a dictionary")
            continue
    return errors

