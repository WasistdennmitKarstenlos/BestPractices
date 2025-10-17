import smart_house as sm
import time

TEST_STATES = ("PASS", "FAIL", "ERROR")
PASS, FAIL, ERROR = TEST_STATES

# Parent-Classes
# Device Test Cases
def test_device_create():
    d = sm.device_new("Generic device","Living Room",100,"off")
    assert d["name"] == "Generic device" and d["location"] == "Living Room" and d["base_power"] == 100 and d["status"] == "off"
    
def test_device_toggle_status_on():
    d = sm.device_new("Generic device","Living Room",100,"off")
    d["_class"]["toggle_status"](d)
    assert d["status"] == "on"

def test_toggle_status_off():
    d = sm.device_new("Generic device","Living Room",100,"on")
    d["_class"]["toggle_status"](d)
    assert d["status"] == "off"

def test_device_get_power_consumption_not_implemented():
    d = sm.device_new("Generic device","Living Room",100,"off")

    try:
        power_consumption = d["_class"]["get_power_consumption"](d)
    except NotImplementedError:
        pass
    else:
        assert False, "NotImplementedError was not raised"
        
def test_device_describe_device_not_implemented():
    d = sm.device_new("Generic device","Living Room",100,"off")

    try:
        describe_device = d["_class"]["get_power_consumption"](d)
    except NotImplementedError:
        pass
    else:
        assert False, "NotImplementedError was not raised"


# Connectable Test Cases
def test_connectable_create():
    c = sm.connectable_new()
    assert c["ip"] == "" and c["connected"] == False

def test_connectable_connect():
    c = sm.connectable_new()
    c["_class"]["connect"](c, "10.10.10.3")
    assert c["connected"] == True and c["ip"] == "10.10.10.3"
    
def test_connectable_disconnect():
    c = sm.connectable_new()
    c["_class"]["connect"](c, "10.10.10.3")
    c["_class"]["disconnect"](c)
    assert c["connected"] == False and c["ip"] == "10.10.10.3"
    
def test_connectable_is_connected_disconnected():
    c = sm.connectable_new()    
    assert c["_class"]["is_connected"](c) == False
    
def test_connectable_is_connected_connected():
    c = sm.connectable_new()
    c["_class"]["connect"](c, "10.10.10.3")
    assert c["_class"]["is_connected"](c) == True


# Sub-Classes
# Light Test Cases
# Unit tests
def test_light_create():
    l = sm.light_new("Living Room Light","Living Room",60,"off", 800)
    assert l["name"] == "Living Room Light" and l["location"] == "Living Room" and l["base_power"] == 60 and l["status"] == "off" and l["brightness"] == 800

def test_light_get_power_consumption_on():
    l = sm.light_new("Living Room Light","Living Room",60,"on", 800)
    power_consumption = l["_class"]["get_power_consumption"](l)
    assert power_consumption == 60 * 800 / 100

def test_light_get_power_consumption_off():
    l = sm.light_new("Living Room Light","Living Room",60,"off", 800)
    power_consumption = l["_class"]["get_power_consumption"](l)
    assert power_consumption == 0

def test_light_describe_device():
    l = sm.light_new("Living Room Light","Living Room",60,"on", 800)
    description = l["_class"]["describe_device"](l)
    assert description == "The Living Room Light is located in the Living Room, is currently on, and is currently set to 800% brightness."

def test_light_toggle_status_on():
    l = sm.light_new("Living Room Light","Living Room",60,"off", 800)
    l["_class"]["toggle_status"](l)
    assert l["status"] == "on"

def test_light_toggle_status_off():
    l = sm.light_new("Living Room Light","Living Room",60,"on", 800)
    l["_class"]["toggle_status"](l)
    assert l["status"] == "off"



# Thermostat Test Cases
# Unit tests
def test_thermostat_create():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25)
    assert t["name"] == "Living Room Thermostat" and t["location"] == "Living Room" and t["base_power"] == 1500 and t["status"] == "on" and t["room_temperature"] == 22 and t["target_temperature"] == 22

def test_set_target_temperature():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25)
    t["_class"]["set_target_temperature"](t, 24)
    assert t["target_temperature"] == 24

def test_get_target_temperature():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25)
    target_temp = t["_class"]["get_target_temperature"](t)
    assert target_temp == 25

def test_thermostat_get_power_consumption_on():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25, ip="10.0.0.1")
    power_consumption = t["_class"]["get_power_consumption"](t)
    assert power_consumption == 1500 * abs(25 - 22)

def test_thermostat_get_power_consumption_off():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"off", 22, 25)
    power_consumption = t["_class"]["get_power_consumption"](t)
    assert power_consumption == 0

# checks if inheritance from connectable works
def test_thermostat_connect():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25)
    t["_class"]["connect"](t, "10.0.0.1")
    assert t["connected"] == True
    assert t["ip"] == "10.0.0.1"

def test_thermostat_disconnect():
    t = sm.thermostat_new("Living Room Thermostat", "Living Room", 1500, "on", 22, 25, ip="10.0.0.1")
    t["_class"]["disconnect"](t)
    assert t["connected"] == False
    # IP is captured altough disconnected
    assert t["ip"] == "10.0.0.1"

def test_thermostat_describe_device_is_connected():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25, ip="10.0.0.1")
    description = t["_class"]["describe_device"](t)
    assert description == "The Living Room Thermostat is located in the Living Room, is currently on, and is currently set to 25 degrees Celsius in an 22 degree room. It is currently connected to server 10.0.0.1."

def test_thermostat_describe_device_not_connected():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"off", 22, 25)
    description = t["_class"]["describe_device"](t)
    assert description == "The Living Room Thermostat is located in the Living Room, is currently off, and is currently set to 25 degrees Celsius in an 22 degree room. It is currently disconnected."

def test_thermostat_toggle_status_on():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"off", 22, 25)
    t["_class"]["toggle_status"](t)
    assert t["status"] == "on"

def test_thermostat_toggle_status_off():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25)
    t["_class"]["toggle_status"](t)
    assert t["status"] == "off"



# Camera Test Cases
# Unit tests
def test_camera_create():
    c = sm.camera_new("Front Door Camera","Front Door",5,"on", 7, "10.0.0.1")
    assert c["name"] == "Front Door Camera" and c["location"] == "Front Door" and c["base_power"] == 5 and c["status"] == "on" and c["resolution"] == "1080p" and c["ip"] == "10.0.0.1"

def test_camera_get_power_consumption_on():
    c = sm.camera_new("Front Door Camera","Front Door",5,"on", 7, "10.0.0.1")
    assert c["_class"]["get_power_consumption"](c) == 35

def test_camera_get_power_consumption_off():
    c = sm.camera_new("Front Door Camera","Front Door",5,"off", 7, "10.0.0.1")
    assert c["_class"]["get_power_consumption"](c) == 0

# checks if inheritance from connectable works
def test_camera_connect():
    c = sm.camera_new("Kitchen Camera", "Kitchen", 500, "on", 8)
    c["_class"]["connect"](c, "10.0.0.1")
    assert c["connected"] == True
    assert c["ip"] == "10.0.0.1"

def test_camera_disconnect():
    c = sm.camera_new("Kitchen Camera", "Kitchen", 500, "off", 8, ip="10.0.0.1")
    c["_class"]["disconnect"](c)
    assert c["connected"] == False
    # IP is captured altough disconnected
    assert c["ip"] == "10.0.0.1"

# low resolution and disconnected
def test_camera_describe_device_low_res_disconnected():
    c = sm.camera_new("Front Door Cam", "Entrance", 100, "on", 3)
    description = c["_class"]["describe_device"](c)
    expected = "The Front Door Cam is located in the Entrance, is currently on, and is a low resolution sensor. It is currently disconnected."
    assert description == expected

# medium resolution and connected
def test_camera_describe_device_medium_res_connected():
    c = sm.camera_new("Garage Cam", "Garage", 100, "on", 7, ip="10.0.0.2")
    c["_class"]["connect"](c, "10.0.0.2")
    description = c["_class"]["describe_device"](c)
    expected = "The Garage Cam is located in the Garage, is currently on, and is a medium resolution sensor. It is currently connected to server 10.0.0.2."
    assert description == expected

# high resolution but off
def test_camera_describe_device_high_res_off():
    c = sm.camera_new("Backyard Cam", "Backyard", 100, "off", 12)
    description = c["_class"]["describe_device"](c)
    expected = "The Backyard Cam is located in the Backyard, is currently off, and is a high resolution sensor. It is currently disconnected."
    assert description == expected

def test_camera_toggle_status_on():
    c = sm.camera_new("Front Door Camera","Front Door",5,"off", "1080p", "10.0.0.3")
    c["_class"]["toggle_status"](c)
    assert c["status"] == "on"

def test_camera_toggle_status_off():
    c = sm.camera_new("Front Door Camera","Front Door",5,"on", "1080p", "10.0.0.3")
    c["_class"]["toggle_status"](c)
    assert c["status"] == "off"



# Run all tests
def run_tests():
    print("======Test Suite Start======")
    test_results = {PASS:0, FAIL:0, ERROR:0}
    
    start = time.perf_counter()
    for (name, test) in globals().items():
        if not name.startswith("test_"):
            continue
        try:
            test()
            result = PASS
            test_results[PASS] += 1
        except AssertionError:
            result = FAIL
            test_results[FAIL] += 1
        except Exception:
            result = ERROR
            test_results[ERROR] += 1
        dur = time.perf_counter() - start     
        
        if result == PASS:
            print(f"{test.__name__}: \033[32m{result}\033[0m in {dur:.4f}s")
        elif result == FAIL:
            print(f"{test.__name__}: \033[33m{result}\033[0m in {dur:.4f}s")
        else:  # ERROR
            print(f"{test.__name__}: \033[31m{result}\033[0m in {dur:.4f}s")
    print(f"======= \033[32m{test_results[PASS]} passed\033[0m, \033[33m{test_results[FAIL]} failed\033[0m, \033[31m{test_results[ERROR]} error\033[0m =======")

run_tests()