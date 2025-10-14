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
        print(f"{test.__name__}: {result} in {dur:.4f}s")   
    print(f"======={test_results[PASS]} passed, {test_results[FAIL]} failed, {test_results[ERROR]} error=======")

run_tests()