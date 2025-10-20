import smart_house as sm
import time
import sys
import inspect


TEST_STATES = ("PASS", "FAIL", "ERROR")
PASS, FAIL, ERROR = TEST_STATES

# Parent-Classes
# Device Test Cases
def test_device_create():
    d = sm.device_new("Generic device","Living Room",100,"off")
    assert d["name"] == "Generic device" and d["location"] == "Living Room" and d["base_power"] == 100 and d["status"] == "off"
    
def test_device_toggle_status_on():
    d = sm.device_new("Generic device","Living Room",100,"off")
    sm.call(d, "toggle_status")
    assert d["status"] == "on"

def test_toggle_status_off():
    d = sm.device_new("Generic device","Living Room",100,"on")
    sm.call(d, "toggle_status")
    assert d["status"] == "off"

def test_device_get_power_consumption_not_implemented():
    d = sm.device_new("Generic device","Living Room",100,"off")

    try:
        power_consumption = sm.call(d, "get_power_consumption")
    except NotImplementedError:
        pass
    else:
        assert False, "NotImplementedError was not raised"
        
def test_device_describe_device_not_implemented():
    d = sm.device_new("Generic device","Living Room",100,"off")

    try:
        describe_device = sm.call(d, "get_power_consumption")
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
    sm.call(c, "connect", "10.10.10.3")
    assert c["connected"] == True and c["ip"] == "10.10.10.3"
    
def test_connectable_disconnect():
    c = sm.connectable_new()
    sm.call(c, "connect", "10.10.10.3")
    sm.call(c, "disconnect")
    assert c["connected"] == False and c["ip"] == "10.10.10.3"
    
def test_connectable_is_connected_disconnected():
    c = sm.connectable_new()    
    assert sm.call(c, "is_connected") == False
    
def test_connectable_is_connected_connected():
    c = sm.connectable_new()
    sm.call(c, "connect", "10.10.10.3")
    assert sm.call(c, "is_connected") == True


# Sub-Classes
# Light Test Cases
# Unit tests
def test_light_create():
    l = sm.light_new("Living Room Light","Living Room",60,"off", 800)
    assert l["name"] == "Living Room Light" and l["location"] == "Living Room" and l["base_power"] == 60 and l["status"] == "off" and l["brightness"] == 800

def test_light_get_power_consumption_on():
    l = sm.light_new("Living Room Light","Living Room",60,"on", 800)    
    power_consumption = sm.call(l, "get_power_consumption")
    assert power_consumption == 60 * 800 / 100

def test_light_get_power_consumption_off():
    l = sm.light_new("Living Room Light","Living Room",60,"off", 800)
    power_consumption = sm.call(l, "get_power_consumption")
    assert power_consumption == 0

def test_light_describe_device():
    l = sm.light_new("Living Room Light","Living Room",60,"on", 800)
    description = sm.call(l, "describe_device")
    assert description == "The Living Room Light is located in the Living Room, is currently on, and is currently set to 800% brightness."

def test_light_toggle_status_on():
    l = sm.light_new("Living Room Light","Living Room",60,"off", 800)
    sm.call(l, "toggle_status")
    assert l["status"] == "on"

def test_light_toggle_status_off():
    l = sm.light_new("Living Room Light","Living Room",60,"on", 800)
    sm.call(l, "toggle_status")
    assert l["status"] == "off"

# Positive Test
def test_light_positive_set_brightness_valid():
    l = sm.light_new("Test Light", "Kitchen", 50, "on", 75)
    # Test valid brightness operation
    l["brightness"] = 90
    assert l["brightness"] == 90 and sm.call(l, "get_power_consumption") == round(50 * 90 / 100)

# Negative Test
def test_light_negative_extreme_brightness():
    l = sm.light_new("Extreme Light", "Test", 100, "on", 100000)
    power = sm.call(l, "get_power_consumption")
    assert power == 100000

# Boundary Test
def test_light_boundary_brightness_zero():
    l = sm.light_new("Zero Brightness Light", "Closet", 100, "on", 0)
    power = sm.call(l, "get_power_consumption")
    assert power == 0

# Error Test
def test_light_error_missing_attribute():
    l = sm.light_new("Incomplete Light", "Storage", 50, "on", 60)
    # Delete required attributte
    del l["brightness"]
    try:
        sm.call(l, "get_power_consumption")
        # When trying to access missing key in dictionary -> KeyError
        assert False, "Should have raised KeyError"
    except KeyError:
        pass


# Thermostat Test Cases
# Unit tests
def test_thermostat_create():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25)
    assert t["name"] == "Living Room Thermostat" and t["location"] == "Living Room" and t["base_power"] == 1500 and t["status"] == "on" and t["room_temperature"] == 22 and t["target_temperature"] == 25

def test_set_target_temperature():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25)
    sm.call(t, "set_target_temperature", 24)
    assert t["target_temperature"] == 24

def test_get_target_temperature():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25)
    target_temp = sm.call(t, "get_target_temperature")
    assert target_temp == 25

def test_thermostat_get_power_consumption_on():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25)
    power_consumption = sm.call(t, "get_power_consumption")
    assert power_consumption == 1500 * abs(25 - 22)

def test_thermostat_get_power_consumption_off():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"off", 22, 25)
    power_consumption = sm.call(t, "get_power_consumption")
    assert power_consumption == 0

# checks if inheritance from connectable works
def test_thermostat_connect():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25)
    sm.call(t, "connect", "10.0.0.1")
    assert t["connected"] == True and t["ip"] == "10.0.0.1"

def test_thermostat_disconnect():
    t = sm.thermostat_new("Living Room Thermostat", "Living Room", 1500, "on", 22, 25)
    sm.call(t, "connect", "10.0.0.1")
    sm.call(t, "disconnect")
    assert t["connected"] == False and t["ip"] == "10.0.0.1"

def test_thermostat_describe_device_is_connected():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25)
    sm.call(t, "connect", "10.0.0.1")
    description = sm.call(t, "describe_device")
    assert description == "The Living Room Thermostat is located in the Living Room, is currently on, and is currently set to 25 degrees Celsius in an 22 degree room. It is currently connected to server 10.0.0.1."

def test_thermostat_describe_device_not_connected():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"off", 22, 25)
    description = sm.call(t, "describe_device")
    assert description == "The Living Room Thermostat is located in the Living Room, is currently off, and is currently set to 25 degrees Celsius in an 22 degree room. It is currently disconnected."

def test_thermostat_toggle_status_on():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"off", 22, 25)
    sm.call(t, "toggle_status")
    assert t["status"] == "on"

def test_thermostat_toggle_status_off():
    t = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25)
    sm.call(t, "toggle_status")
    assert t["status"] == "off"

# Positive Test
def test_thermostat_positive_temperature_adjustment():
    t = sm.thermostat_new("Bedroom Thermostat", "Bedroom", 1000, "on", 18, 22)
    sm.call(t, "set_target_temperature", 20)
    power = sm.call(t, "get_power_consumption")
    assert sm.call(t, "get_target_temperature") == 20 and power == 1000 * abs(20 - 18)

# Negative Test
def test_thermostat_negative_extreme_temperature():
    t = sm.thermostat_new("Extreme Thermostat", "Lab", 1000, "on", -50, 150)
    power = sm.call(t, "get_power_consumption")
    assert power == 200000

# Boundary Test
def test_thermostat_boundary_high_temperature_difference():
    t = sm.thermostat_new("Extreme Thermostat", "Freezer", 2000, "on", -10, 30)
    power = sm.call(t, "get_power_consumption")
    assert power == 80000

# Error Test
def test_thermostat_error_missing_temperature_attribute():
    t = sm.thermostat_new("Error Thermostat", "Utility", 1100, "on", 19, 22)
    del t["target_temperature"]
    try:
        sm.call(t, "get_power_consumption")
        # KeyError than, when trying to access missing key in dictionary
        assert False, "Should have raised KeyError"
    except KeyError:
        pass


# Camera Test Cases
# Unit tests
def test_camera_create():
    c = sm.camera_new("Front Door Camera","Front Door",5,"on", "medium")
    assert c["name"] == "Front Door Camera" and c["location"] == "Front Door" and c["base_power"] == 5 and c["status"] == "on" and c["resolution_factor"] == "medium" and c["ip"] == ""

def test_camera_get_power_consumption_on():
    c = sm.camera_new("Front Door Camera","Front Door",5,"on", 7)
    assert sm.call(c, "get_power_consumption") == 35

def test_camera_get_power_consumption_off():
    c = sm.camera_new("Front Door Camera","Front Door",5,"off", 7)
    assert sm.call(c, "get_power_consumption") == 0

# checks if inheritance from connectable works
def test_camera_connect():
    c = sm.camera_new("Kitchen Camera", "Kitchen", 500, "on", 8)
    sm.call(c, "connect", "10.0.0.1")
    assert c["connected"] == True and c["ip"] == "10.0.0.1"

def test_camera_disconnect():
    c = sm.camera_new("Kitchen Camera", "Kitchen", 500, "off", 8)
    sm.call(c, "connect", "10.0.0.1")
    sm.call(c, "disconnect")
    assert c["connected"] == False and c["ip"] == "10.0.0.1"

# low resolution and disconnected
def test_camera_describe_device_low_res_disconnected():
    c = sm.camera_new("Front Door Cam", "Entrance", 100, "on", 3)
    description = sm.call(c, "describe_device")
    expected = "The Front Door Cam is located in the Entrance, is currently on, and is a low resolution sensor. It is currently disconnected."
    assert description == expected

# medium resolution and connected
def test_camera_describe_device_medium_res_connected():
    c = sm.camera_new("Garage Cam", "Garage", 100, "on", 7)
    sm.call(c, "connect", "10.0.0.2")
    description = sm.call(c, "describe_device")
    expected = "The Garage Cam is located in the Garage, is currently on, and is a medium resolution sensor. It is currently connected to server 10.0.0.2."
    assert description == expected

# high resolution but off
def test_camera_describe_device_high_res_off():
    c = sm.camera_new("Backyard Cam", "Backyard", 100, "off", 12)
    description =  sm.call(c, "describe_device")
    expected = "The Backyard Cam is located in the Backyard, is currently off, and is a high resolution sensor. It is currently disconnected."
    assert description == expected

def test_camera_toggle_status_on():
    c = sm.camera_new("Front Door Camera","Front Door",5,"off", "1080p")
    sm.call(c, "toggle_status")
    assert c["status"] == "on"

def test_camera_toggle_status_off():
    c = sm.camera_new("Front Door Camera","Front Door",5,"on", "1080p")
    sm.call(c, "toggle_status")
    assert c["status"] == "off"

# Positive Test
def test_camera_positive_connection_flow():
    c = sm.camera_new("Security Cam", "Entrance", 8, "on", 6)
    sm.call(c, "connect", "10.0.0.1")
    description = sm.call(c, "describe_device")
    assert c["connected"] == True and "10.0.0.1" in description and "medium resolution" in description

# Negative Test
def test_camera_negative_low_resolution():
    c = sm.camera_new("Low Res_Camera", "Storage", 10, "on", -5)
    power = sm.call(c, "get_power_consumption")
    assert power == -50

# Boundary Test
def test_camera_boundary_resolution_five():
    c = sm.camera_new("Cam 5", "Hallway", 10, "on", 5)
    description = sm.call(c, "describe_device")
    # Resolution_factor >= 5 should be medium
    assert "medium resolution" in description

# Error Test
def test_camera_error_invalid_method():
    c = sm.camera_new("Method Error Cam", "Porch", 5, "on", 4)
    try:
        sm.call(c, "set_brightness", 100)
        # NotImplementedError from find()
        assert False, "Should have raised NotImplementedError"
    except NotImplementedError:
        pass

# Smart House Management Test Cases
def setup():
    # Clear devices before each test
    teardown()
    
    l1 = sm.light_new("Living Room Light","Living Room",60,"on", 800)
    l2 = sm.light_new("Bedroom Light","Bedroom",60,"on", 800)
    t1 = sm.thermostat_new("Living Room Thermostat","Living Room",1500,"on", 22, 25)
    t2 = sm.thermostat_new("Dining Room Thermostat","Dining Room",1500,"on", 22, 25)
    c1 = sm.camera_new("Front Door Camera","Front Door",5,"on", 5)
    c2 = sm.camera_new("Back Door Camera","Back Door",5,"on", 5)
    sm.connect(c1, "10.0.0.1")
    sm.connect(t1, "10.0.0.1")
    sm.connect(l1, "10.0.0.1")
    sm.connect(c2, "10.0.0.2")

def teardown():
    # Clear devices after each test
    sm.devices["lights"].clear()
    sm.devices["thermostats"].clear()
    sm.devices["cameras"].clear()

def test_shm_calculate_total_power_consumption():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "calculate_total_power_consumption", search_type=None, search_room=None)
    assert expected == 10010
    

def test_shm_calculate_total_power_consumption_lights():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "calculate_total_power_consumption", search_type=sm.Light, search_room=None)
    assert expected == 960
    
def test_shm_calculate_total_power_consumption_thermostats():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "calculate_total_power_consumption", search_type=sm.Thermostat, search_room=None)
    assert expected == 9000
    
def test_shm_calculate_total_power_consumption_cameras():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "calculate_total_power_consumption", search_type=sm.Camera, search_room=None)
    assert expected == 50
    
def test_shm_get_all_device_description_filter_type_light():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "get_all_device_description", search_type=sm.Light, search_room=None)
    assert expected == ['The Living Room Light is located in the Living Room, is currently on, and is currently set to 800% brightness.', 'The Bedroom Light is located in the Bedroom, is currently on, and is currently set to 800% brightness.']


def test_shm_get_all_device_description_filter_type_camera():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "get_all_device_description", search_type=sm.Camera, search_room=None)
    assert expected == ['The Front Door Camera is located in the Front Door, is currently on, and is a medium resolution sensor. It is currently connected to server 10.0.0.1.', 'The Back Door Camera is located in the Back Door, is currently on, and is a medium resolution sensor. It is currently connected to server 10.0.0.2.']

def test_shm_get_all_device_description_filter_type_thermostat():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "get_all_device_description", search_type=sm.Thermostat, search_room=None)
    assert expected == ['The Living Room Thermostat is located in the Living Room, is currently on, and is currently set to 25 degrees Celsius in an 22 degree room. It is currently connected to server 10.0.0.1.', 'The Dining Room Thermostat is located in the Dining Room, is currently on, and is currently set to 25 degrees Celsius in an 22 degree room. It is currently disconnected.']


def test_shm_get_all_device_description_filter_room_dining():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "get_all_device_description", search_type=None, search_room="Dining Room")
    assert expected == ['The Dining Room Thermostat is located in the Dining Room, is currently on, and is currently set to 25 degrees Celsius in an 22 degree room. It is currently disconnected.']

def test_shm_get_all_device_description_filter_room_living():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "get_all_device_description", search_type=None, search_room="Living Room")
    assert expected == ['The Living Room Light is located in the Living Room, is currently on, and is currently set to 800% brightness.', 'The Living Room Thermostat is located in the Living Room, is currently on, and is currently set to 25 degrees Celsius in an 22 degree room. It is currently connected to server 10.0.0.1.']

def test_shm_get_all_device_description_filter_room_bed():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "get_all_device_description", search_type=None, search_room="Bedroom")
    assert expected == ['The Bedroom Light is located in the Bedroom, is currently on, and is currently set to 800% brightness.']

def test_shm_get_all_device_description_filter_room_and_type():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "get_all_device_description", search_type=sm.Light, search_room="Living Room")
    assert expected == ['The Living Room Light is located in the Living Room, is currently on, and is currently set to 800% brightness.']

def test_shm_get_all_device_description_filter_room_not_exist():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "get_all_device_description", search_type=None, search_room="Attic")
    assert expected == []
    
def test_shm_get_all_connected_devices():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "get_all_connected_devices", ip=None)
    assert expected == ['The Front Door Camera is located in the Front Door, is currently on, and is a medium resolution sensor. It is currently connected to server 10.0.0.1. The Powerconsumption is: 25.', 'The Back Door Camera is located in the Back Door, is currently on, and is a medium resolution sensor. It is currently connected to server 10.0.0.2. The Powerconsumption is: 25.', 'The Living Room Thermostat is located in the Living Room, is currently on, and is currently set to 25 degrees Celsius in an 22 degree room. It is currently connected to server 10.0.0.1. The Powerconsumption is: 4500.']
    
def test_shm_get_all_connected_devices_filter_by_ip():
    setup()
    mysmarthome = sm.shm_new("My Smart Home")

    expected = sm.call(mysmarthome, "get_all_connected_devices", ip='10.0.0.1')
    assert expected == ['The Front Door Camera is located in the Front Door, is currently on, and is a medium resolution sensor. It is currently connected to server 10.0.0.1. The Powerconsumption is: 25.', 'The Living Room Thermostat is located in the Living Room, is currently on, and is currently set to 25 degrees Celsius in an 22 degree room. It is currently connected to server 10.0.0.1. The Powerconsumption is: 4500.']
    



# Run all tests
def run_tests():
    print("======Test Suite Start======")
    test_results = {PASS:0, FAIL:0, ERROR:0}
    
    select = None
    if "--select" in sys.argv:
        index = sys.argv.index("--select")
        if index +1 < len(sys.argv):
            select = sys.argv[index +1]
    
    start = time.perf_counter()

    # sys.argv is a list with command line arguments -> variable verbose is True if --verbose is in the arguments
    verbose = "--verbose" in sys.argv
    # capture names of variables beginning with "test_"
    test_variables = []

    for (name, test) in globals().items():
        if not name.startswith("test_"):
            continue

        # Check if its a function
        if not callable(test):
            test_variables.append(name)
            if verbose:
                print(f"Skipping variable: {name} (type: {type(test).__name__})")
            continue
        # Example:
        # No Verbose: python test_smart_house.py -> just tests run, variables skipped silently
        # With Verbose: python test_smart_house.py --verbose -> prints skipped variable names and types

        if select:
            if not select in name:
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

    # report skipped test_variables if verbose
    if verbose and test_variables:
        print(f"\n======= Found {len(test_variables)} test variables (skipped) =======")
        for var in test_variables:
            print(f"  - {var}")

    print(f"======= \033[32m{test_results[PASS]} passed\033[0m, \033[33m{test_results[FAIL]} failed\033[0m, \033[31m{test_results[ERROR]} error\033[0m =======")


# Showcase: test_variables that are not functions
test_ex_v = "This is a test string"
test_num = 42
test_list = [1, 2, 3]
test_dict = {"Nearly": "done"}
test_states_c = TEST_STATES


run_tests()


