# Device: Method Definitions
def make(cls, *args):
    return cls["_new"](*args)

def toggle_status(obj):
    obj["status"] = "off" if (obj["status"] == "on") else "on"

def get_power_consumption(obj):
    raise NotImplementedError("get_power_consumption method must be implemented in subclass")

def describe_device(obj):
    raise NotImplementedError("describe_device method must be implemented in subclass")

# Device: Class Definition
Device = {
    "_classname":"Device",
    "_parent":None,
    "toggle_status": toggle_status,
    "get_power_consumption": get_power_consumption,
    "describe_device": describe_device
}

# Device: Construction Function
def device_new(name, location, base_power, status):
    return {
        "name":name,
        "location":location,
        "base_power":base_power,
        "status":status,
        "_class":Device
    }



# Connectable: Method Definitions
def connect(obj, ip):
    obj["ip"] = ip
    obj["connected"] = True

def disconnect(obj):
    obj["connected"] = False
    
def is_connected(obj):
    return obj["connected"]
    
# Connectable: Class Definition
Connectable = {
    "_classname":"Connectable",
    "_parent":None,
    "connect": connect,
    "disconnect": disconnect,
    "is_connected": is_connected
}

# Connectable: Construction Function
def connectable_new(ip):
    return {
        "connected":False,
        "ip":ip,
        "_class":Connectable
    }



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

# Light: Method definitions
def get_power_consumption(thing):
    return round(thing['base_power'] * thing['brightness'] / 100)


def describe_device(thing):
    return f"The {thing['name']} is located in the {thing['location']}, is currently {thing['status']}, and is currently set to {thing['brightness']}% brightness."


# Light: Construction definition
def light_new(name, location, base_power, status, brightness):
    return {
        "name":name,
        "location":location,
        "base_power":base_power,
        "status":status,
        "_class":Light,
        "brightness":brightness
    }

# Light: Class definition
Light = {
    "get_power_consumption": get_power_consumption,
    "describe_device": describe_device,
    "_classname": "Light",
    "_new": light_new,
    "_parent": Device
}

bedroom_light = make(Light, "Bedtable Light", "Bedroom", 300, "off", 70)
device = device_new("Thermostat", "Living Room", 5.0, "off")
call(device, "toggle_status")
print(device["status"])  # Should print "on"
call(device, "toggle_status")
print(device["status"])  # Should print "off"
print(call(bedroom_light, "describe_device"))
