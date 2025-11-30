import yaml


#     #convert Value to Proper Python
#     #yaml.load returns a python object(we are just creating a quick yaml data with a dummy)
#     #converts string dict "{'apples':1,'bacon':2}" to python dict
#     #useful because sometimes we need to stringify settings this way (like in Dockerfiles)


# def yaml_coerce(value):
#     if not isinstance(value, str):
#         return value

#     value = value.strip()  # remove spaces/newlines
#     try:
#         return yaml.safe_load(value)
#     except:
#         return value
# or
def yaml_coerce(value):
    if isinstance(value, str):
        try:
            return yaml.safe_load(value.strip())
        except:
            return value
    return value
