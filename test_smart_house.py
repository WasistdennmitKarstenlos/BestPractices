import smart_house as sm
import time

TEST_STATES = ("PASS", "FAIL", "ERROR")
PASS, FAIL, ERROR = TEST_STATES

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