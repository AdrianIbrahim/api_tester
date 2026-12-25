"must implement later for case max < min"



def generate_classes(schema):
    if schema.get("type") == "integer":
        return generate_integer_classes(schema)

    elif schema.get("type") == "string":
        return generate_string_classes(schema)

    elif schema.get("type") == "boolean":
        return generate_boolean_classes(schema)

    return []

def generate_integer_classes(schema):
    response = [{"value": "abc","valid": False,"class":"string"},
                {"value": 1.5,"valid": False,"class":"float"},
                {"value": True,"valid": False,"class":"boolean"}]
    if schema.get("type") =="integer":
        if "minimum" in schema and "maximum" in schema:
                x = (schema.get("minimum") + schema.get("maximum")) // 2
                y = schema.get("minimum") -1
                z = schema.get("maximum") + 1
                response.append({"value": x,"valid": True,"class":"valid_representative"})
                response.append({"value": y,"valid": False,"class":"invalid_representative"})
                response.append({"value": z,"valid": False,"class":"invalid_representative"})
                response.append({"value": schema.get("minimum"),"valid": True,"class":"valid_representative"})
                response.append({"value": schema.get("maximum"),"valid": True,"class":"valid_representative"})
                #only min
        elif "minimum" in schema and "maximum" not in schema:
                    x = schema.get("minimum") + 1
                    y = schema.get("minimum") - 1
                    response.append({"value": x,"valid": True,"class":"valid_representative"})
                    response.append({"value": y,"valid": False,"class":"invalid_representative"})
                    response.append({"value": schema.get("minimum"),"valid": True,"class":"valid_representative"})
                    #only max
        elif "minimum" not in schema and "maximum" in schema:
                    x = schema.get("maximum") - 1
                    z = schema.get("maximum") + 1
                    response.append({"value": x,"valid": True,"class":"valid_representative"})
                    response.append({"value": z,"valid": False,"class":"invalid_representative"})
                    response.append({"value": schema.get("maximum"),"valid": True,"class":"valid_representative"})
        else:
                    response.append({"value": 5,"valid": True,"class":"valid_representative"})
        return response
    return []

def generate_string_classes(schema):
    response = [{"value": 123,"valid": False,"class":"integer"},
                {"value": 1.5,"valid": False,"class":"float"},
                {"value": True,"valid": False,"class":"boolean"}]
    if schema.get("type") == "string":
        if "minLength" in schema and "maxLength" in schema:
                   if schema.get("maxLength") == 0 and schema.get("minLength") == 0:
                       response.append({"value": "","valid": True,"class":"valid_representative"})
                       response.append({"value": "a","valid": False,"class":"invalid_representative"})
                   elif schema.get("minLength") == 0 and schema.get("maxLength") > 0:
                       x = "a" * (schema.get("maxLength") // 2)
                       response.append({"value": x,"valid": True,"class":"valid_representative"})
                       response.append({"value": "","valid": True,"class":"valid_representative"})
                       response.append({"value": "a" * (schema.get("maxLength") + 1),"valid": False,"class":"invalid_representative"})
                   elif schema.get("minLength") <= schema.get("maxLength"):
                       x = "a" * ((schema.get("minLength") + schema.get("maxLength")) // 2)
                       y = "a" * (schema.get("minLength") - 1)
                       z = "a" * (schema.get("maxLength") + 1)
                       response.append({"value": x,"valid": True,"class":"valid_representative"})
                       response.append({"value": y,"valid": False,"class":"invalid_representative"})
                       response.append({"value": z,"valid": False,"class":"invalid_representative"})
                       response.append({"value": "a" * schema.get("minLength"),"valid": True,"class":"valid_representative"})
                       response.append({"value": "a" * schema.get("maxLength"),"valid": True,"class":"valid_representative"})
                       #only min
        elif "minLength" in schema and "maxLength" not in schema:

                               x = "a" * (schema.get("minLength") + 1)
                               y = "a" * (schema.get("minLength") - 1)
                               response.append({"value": y,"valid": False,"class":"invalid_representative"})
                               response.append({"value": x,"valid": True,"class":"valid_representative"})
                           #only max
        elif "minLength" not in schema and "maxLength" in schema:
                           if schema.get("maxLength") == 0:
                               response.append({"value": "","valid": True,"class":"valid_representative"})
                               response.append({"value": "a","valid": False,"class":"invalid_representative"})
                           else:      
                             z = "a" * (schema.get("maxLength") + 1)
                             x = "a" *(schema.get("maxLength") - 1)
                             y = "a" * (schema.get("maxLength") // 2)
                             response.append({"value": y,"valid": True,"class":"valid_representative"})
                             response.append({"value": x,"valid": True,"class":"valid_representative"})
                             response.append({"value": z,"valid": False,"class":"invalid_representative"})
        else:
                           response.append({"value": "abcdef","valid": True,"class":"valid_representative"})
        return response
    return []
def generate_boolean_classes(schema):
    if schema.get("type") == "boolean":
         response = [{"value": 123,"valid": False,"class":"integer"},
                {"value": 1.5,"valid": False,"class":"float"},
                {"value": "abc","valid": False,"class":"string"},
                {"value": True,"valid": True,"class":"true"},
                {"value": False,"valid": True,"class":"false"},
                {"value": "True","valid": False,"class":"true"},
                {"value": "False","valid": False,"class":"false"}]
         return response
    return []


