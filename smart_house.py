
# Call a method on an object
def call(obj, method_name, *args):
    method = find(obj["_class"], method_name)
    return method(obj, *args)

# Find a method in the class hierarchy
def find(cls, method_name):
    while cls is not None:
        if method_name in cls:
            return cls[method_name]
        cls = cls["_parent"]
    raise NotImplementedError(f"Method {method_name} is not implemented")