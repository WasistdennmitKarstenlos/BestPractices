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
# Multiple inheritance, recursively
def find(cls, method_name):
    # Search directly in class
    if method_name in cls:
        return cls[method_name]
    # Just one parent
    if "_parent" in cls and cls["_parent"] is not None:
        return find(cls["_parent"], method_name)
    # Multiple Parents
    if "_parents" in cls:
        for parent in cls["_parents"]:
            try:
                return find(parent, method_name)
            except NotImplementedError:
                pass
    # Nothing found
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



# Thermostat: Method definitions
def set_target_temperature(obj, temperature):
    obj["target_temperature"] = temperature

def get_target_temperature(obj):
    return obj["target_temperature"]

def get_power_consumption(obj):
    # Exercise sheet -> consumption = base_power * |target_temperature - room_temperature|
    return obj["base_power"] * abs(obj["target_temperature"] - obj["room_temperature"])

def describe_device(obj):
    base_description = f"The {obj['name']} is located in the {obj['location']}, is currently {obj['status']}, and is currently set to {obj['target_temperature']} degrees Celsius in an {obj['room_temperature']} degree room. "

    if call(obj, "is_connected"):
        connection_text = f"It is currently connected to server {obj['ip']}."
    else:
        connection_text = "It is currently disconnected."
    return base_description + connection_text


# Thermostat: Construction definition
def thermostat_new(name, location, base_power, status, room_temperature, target_temperature, ip=None):
    thermostat = {
        "name": name,
        "location": location,
        "base_power": base_power,
        "status": status,
        "room_temperature": room_temperature,
        "target_temperature": target_temperature,
        "_class": Thermostat,
        "connected": False,
        "ip": ip
    }
    return thermostat


# Thermostat: Class definition
Thermostat = {
    "_classname": "Thermostat",
    # 2 parents, but just one spot. -> Second one (Connectable) manually.
    "_parent": Device,
    "_new": thermostat_new,
    "set_target_temperature": set_target_temperature,
    "get_target_temperature": get_target_temperature,
    "get_power_consumption": get_power_consumption,
    "describe_device": describe_device,
    # Second parent manually:
    "connect": connect,
    "disconnect": disconnect,
    "is_connected": is_connected
}



# Camera: Method definitions
def get_power_consumption(obj):
    return obj["base_power"] * obj["resolution_factor"]

def describe_device(obj):
    base_description = f"The {obj['name']} is located in the {obj['location']}, is currently {obj['status']}, and is a "

    res = obj["resolution_factor"]
    if res < 5:
        res_text = "low resolution sensor. "
    elif res < 10:
        res_text = "medium resolution sensor. "
    else:
        res_text = "high resolution sensor. "

    if call(obj, "is_connected"):
        connection_text = f"It is currently connected to server {obj['ip']}."
    else:
        connection_text = "It is currently disconnected."
    return base_description + res_text + connection_text


# Camera: Construction definition
def camera_new(name, location, base_power, status, resolution_factor, ip=None):
    camera = {
        "name": name,
        "location": location,
        "base_power": base_power,
        "status": status,
        "resolution_factor": resolution_factor,
        "_class": Camera,
        "connected": False,
        "ip": ip
    }
    return camera


# Camera: Class definition
Camera = {
    "_classname": "Camera",
    # 2 parents, but just one spot. -> Second one (Connectable) manually.
    "_parent": Device,
    "_new": camera_new,
    "get_power_consumption": get_power_consumption,
    "describe_device": describe_device,
    # Second parent manually:
    "connect": connect,
    "disconnect": disconnect,
    "is_connected": is_connected
}



# Create Instances of Device objects
# Subclass Light
bedroom_light = make(Light, "Bedtable Light", "Bedroom", 300, "off", 70)
device = device_new("Thermostat", "Living Room", 5.0, "off")
call(device, "toggle_status")
print(device["status"])  # Should print "on"
call(device, "toggle_status")
print(device["status"])  # Should print "off"
print(call(bedroom_light, "describe_device"))

# Subclass Thermostat
thermostat = make(Thermostat, "Towel Thermostat", "Bathroom", 1200, "on", 18, 24)
call(thermostat, "toggle_status")
print(thermostat["status"])  # Should print "off"
call(thermostat, "toggle_status")
print(thermostat["status"])  # Should print "on"
call(thermostat, "set_target_temperature", 22)
print(call(thermostat, "describe_device"))

# Subclass Camera
living_room_camera = make(Camera, "New RGB Camera", "Living Room", 500, "on", 8)
print(call(living_room_camera, "describe_device"))
call(living_room_camera, "connect", "192.168.0.101")
print(call(living_room_camera, "describe_device"))