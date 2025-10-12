import smart_house as sm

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
