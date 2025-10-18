devices = {
    "lights": [],
    "cameras": [],
    "thermostats": []
}

#SmartHouseManagement: Method Definitions
#Filter for room and kind off device
def shm_filter(obj, search_type=None, search_room=None):
    filtered = []
    if search_type != None:
        if search_type == Light:
            index = "lights"
        elif search_type == Camera:
            index = "cameras"
        elif search_type == Thermostat:
            index = "thermostats"
        for device in obj[index]:
            filtered.append(device)
    else:
        for device in obj["lights"]:
            filtered.append(device) 
        for device in obj["cameras"]:
            filtered.append(device)
        for device in obj["thermostats"]:
            filtered.append(device)
    
    if search_room != None:
        for device in filtered:
            if device["location"] != search_room:
                filtered.remove(device)
    return filtered


def get_all_connected_devices(obj, ip=None):
    filtered = []

    for device in obj["cameras"]:
        filtered.append(device)
    for device in obj["thermostats"]:
        filtered.append(device)
    if ip is not None:
        for device in filtered[:]:
            if device["ip"] != ip:
                filtered.remove(device)
    for device in filtered[:]:
        if device["status"] == "off" :
            filtered.remove(device)
    for device in filtered[:]:
        if device["connected"] == False:
            filtered.remove(device)
    return [
        f"{call(device, 'describe_device')} The Powerconsumption is: {call(device, 'get_power_consumption')}." for device in filtered]
        
#takes the filtered devices from "def shm_filter" and returns the total power consumption
def calculate_total_power_consumption(obj, search_type=None, search_room=None):
    total_power_consumption = 0
    for device in shm_filter(obj, search_type, search_room):
        total_power_consumption += call(device, "get_power_consumption")
    return total_power_consumption

def get_all_device_description(obj, search_type=None, search_room=None):
    return [call(device, "describe_device") for device in shm_filter(obj, search_type, search_room)]


#SmartHouseManagement: Class Definition
SmartHouseManagement = {"_classname": "SmartHouseManagement",
                        "calculate_total_power_consumption": calculate_total_power_consumption,
                        "get_all_device_description": get_all_device_description,
                        "get_all_connected_devices": get_all_connected_devices
                        }

def shm_new(name):
    return {
        "name":name,
        "lights": devices["lights"].copy(),
        "cameras": devices["cameras"].copy(),
        "thermostats": devices["thermostats"].copy(),
        "_class":SmartHouseManagement
    }

#SmartHouseManagement: Construction Function
def add_device(device):
    if device["_class"] == Light:
        devices["lights"].append(device)
    elif device["_class"] == Camera:
        devices["cameras"].append(device)
    elif device["_class"] == Thermostat:
        devices["thermostats"].append(device)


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
def connectable_new():
    return {
        "connected":False,
        "ip":"",
        "_class":Connectable
    }


# Light: Method definitions
def light_get_power_consumption(thing):
    return 0 if thing["status"] == "off" else round(thing['base_power'] * thing['brightness'] / 100)


def light_describe_device(thing):
    return f"The {thing['name']} is located in the {thing['location']}, is currently {thing['status']}, and is currently set to {thing['brightness']}% brightness."


# Light: Construction definition
def light_new(name, location, base_power, status, brightness):
    light = {
        "name":name,
        "location":location,
        "base_power":base_power,
        "status":status,
        "_class":Light,
        "brightness":brightness
    }
    add_device(light)
    return light

# Light: Class definition
Light = {
    "get_power_consumption": light_get_power_consumption,
    "describe_device": light_describe_device,
    "_classname": "Light",
    "_new": light_new,
    "_parent": Device
}



# Thermostat: Method definitions
def set_target_temperature(obj, temperature):
    obj["target_temperature"] = temperature

def get_target_temperature(obj):
    return obj["target_temperature"]

def thermostat_get_power_consumption(obj):
    # Exercise sheet -> consumption = base_power * |target_temperature - room_temperature|
    return 0 if obj["status"] == "off" else obj["base_power"] * abs(obj["target_temperature"] - obj["room_temperature"])

def thermostat_describe_device(obj):
    base_description = f"The {obj['name']} is located in the {obj['location']}, is currently {obj['status']}, and is currently set to {obj['target_temperature']} degrees Celsius in an {obj['room_temperature']} degree room. "

    if call(obj, "is_connected"):
        connection_text = f"It is currently connected to server {obj['ip']}."
    else:
        connection_text = "It is currently disconnected."
    return base_description + connection_text


# Thermostat: Construction definition
def thermostat_new(name, location, base_power, status, room_temperature, target_temperature):
    thermostat = {
        "name": name,
        "location": location,
        "base_power": base_power,
        "status": status,
        "room_temperature": room_temperature,
        "target_temperature": target_temperature,
        "_class": Thermostat,
        "connected": False,
        "ip": ""
    }
    add_device(thermostat)
    return thermostat


# Thermostat: Class definition
Thermostat = {
    "_classname": "Thermostat",
    "_parents": [Device, Connectable],
    "_new": thermostat_new,
    "set_target_temperature": set_target_temperature,
    "get_target_temperature": get_target_temperature,
    "get_power_consumption": thermostat_get_power_consumption,
    "describe_device": thermostat_describe_device,
}



# Camera: Method definitions
def camera_get_power_consumption(obj):
    return 0 if obj["status"] == "off" else obj["base_power"] * obj["resolution_factor"]

def camera_describe_device(obj):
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
def camera_new(name, location, base_power, status, resolution_factor):
    camera = {
        "name": name,
        "location": location,
        "base_power": base_power,
        "status": status,
        "resolution_factor": resolution_factor,
        "_class": Camera,
        "connected": False,
        "ip": ""
    }
    add_device(camera)
    return camera


# Camera: Class definition
Camera = {
    "_classname": "Camera",
    "_parents": [Device, Connectable],
    "_new": camera_new,
    "get_power_consumption": camera_get_power_consumption,
    "describe_device": camera_describe_device,
}



# Call a method on an object
def call(obj, method_name, *args, **kwargs):
    method = find(obj["_class"], method_name)
    return method(obj, *args, **kwargs)

# Find a method in the class hierarchy
# Multiple inheritance, recursively
def find(cls, method_name):
    # Search directly in class
    if method_name in cls:
        return cls[method_name]
    # Multiple Parents
    if "_parents" in cls:
        for parent in cls["_parents"]:
            try:
                return find(parent, method_name)
            except NotImplementedError:
                pass
    # Just one parent
    if "_parent" in cls and cls["_parent"] is not None:
        return find(cls["_parent"], method_name)
    # Nothing found
    raise NotImplementedError(f"Method {method_name} is not implemented")





l = light_new("Living Room Light","Living Room",60,"off", 800)
call(l, "toggle_status")





# # Create Instances of Device objects
# # Subclass Light
# print("\n------- Light -------")
# bedroom_light = make(Light, "Bedtable Light", "Bedroom", 300, "on", 70)
# print(call(bedroom_light, "describe_device"))

# print(">Toggling status to off")
# call(bedroom_light, "toggle_status")
# print(call(bedroom_light, "describe_device"))

# print(">Toggling status to on")
# call(bedroom_light, "toggle_status")
# print(call(bedroom_light, "describe_device"))

# print(">Power Consumption")
# print(call(bedroom_light, "get_power_consumption"))


# # Subclass Thermostat
# print("\n------- Thermostat -------")
# thermostat = make(Thermostat, "Towel Thermostat", "Bathroom", 1200, "on", 18, 24)
# print(call(thermostat, "describe_device"))

# print(">Toggling status to off")
# call(thermostat, "toggle_status")
# print(call(thermostat, "describe_device"))

# print(">Toggling status to on")
# call(thermostat, "toggle_status")
# print(call(thermostat, "describe_device"))

# print(">Setting target temperature to 22")
# call(thermostat, "set_target_temperature", 22)
# print(call(thermostat, "describe_device"))

# print(">Connecting to IP 10.0.0.1")
# call(thermostat, "connect", "10.0.0.1")
# print(call(thermostat, "describe_device"))

# print(">Disconnecting")
# call(thermostat, "disconnect")
# print(call(thermostat, "describe_device"))

# print(">Power Consumption")
# print(call(thermostat, "get_power_consumption"))

# # Subclass Camera
# print("\n------- Camera -------")
# living_room_camera = make(Camera, "New RGB Camera", "Living Room", 500, "on", 8)
# print(call(living_room_camera, "describe_device"))

# print(">Toggling status to off")
# call(living_room_camera, "toggle_status")
# print(call(living_room_camera, "describe_device"))

# print(">Toggling status to on")
# call(living_room_camera, "toggle_status")
# print(call(living_room_camera, "describe_device"))

# print(">Connecting to IP 192.168.0.101")
# call(living_room_camera, "connect", "192.168.0.101")
# print(call(living_room_camera, "describe_device"))

# print(">Disconnecting")
# call(living_room_camera, "disconnect")
# print(call(living_room_camera, "describe_device"))

# print(">Power Consumption")
# print(call(living_room_camera, "get_power_consumption"))

# calculate_total_power_consumption
# print(">Total Power Consumption")
# light1 = make(Light, "Bed Light", "Bathroom", 100, "on", 80)
# light2 = make(Light, "Desk Light", "Office", 120, "on", 60)
# light3 = make(Light, "Bathroom Light", "Bathroom", 80, "off", 90)

# total = calculate_total_power_consumption(search_type=Light)
# print("Total power consumption:", total, "\n")

# total1 = calculate_total_power_consumption(search_room="Bathroom")
# print("Total power consumption in Bathroom:", total1, "\n")

# #get_all_device_description
# print(">Description of all devices")

# description1 = get_all_device_description()
# print("Description of all devices:", description1, "\n")

# description2 = get_all_device_description(search_room="Bathroom")
# print("Description of all devices in Bathroom:", description2, "\n")

# description3 = get_all_device_description(search_type=Light, search_room="Bathroom")
# print("Description of all lights in Bathroom:", description3, "\n")

# # get_all_connected_devices
# print(">All connected devices")
# connected1 = get_all_connected_devices()
# print("This are all connected devices:", connected1, "\n")

# connected2 = get_all_connected_devices("10.0.0.1")
# print("This are all connected devices with the following ip adress: 10.0.0.1", connected2, "\n")

# print(">Connecting Camera")
# call(living_room_camera, "connect", "10.0.0.1")
# connected1 = get_all_connected_devices()
# connected2 = get_all_connected_devices("10.0.0.1")
# print("This are all connected devices:", connected1, "\n")
# print("This are all connected devices with the following ip adress: 10.0.0.1", connected2, "\n")
