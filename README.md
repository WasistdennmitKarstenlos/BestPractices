# Smart House
This software allows managing your smart home. 


## Classes
Our software uses the following classes: 
- Parent Classes
    - Device (Abstract)
    - Connectable
- Subclasses
    - Light
    - Thermostat
    - Camera
- Smart Home Class

### Parent Classes

### Subclasses
### Devices
#### Light
#### Camera 
#### Thermostat

### Smart House Management


# Testing
## Testing Strategy
For our testing strategy we will employ the following test types: 
- Unit Tests: Test individual methods of each class in isolation. 
- Positive Tests: We test that the system behaves as expected with valid inputs. 
- Negative Tests: We test that the system behaves as expected with invalid inputs. 
- Boundary Tests: We test the edges of valid input ranges. (ex: brightness > 100)
- Error Tests: We test if the system triggers exceptions where expected. 

We do:
- ... not use external frameworks
- ... implement a automatic discovery of test cases in our test_smart_house.py file
- ... measure the execution time of our tests
- ... provide the functionality to run only selected tests using the --select pattern parameter
- ... ensure that only functions are called as tests and not variables


## Test Cases
### Parent Classes
### test_device_create
Unit test to check, if an object of the class "device" is created correctly. 

### test_device_toggle_status_on
Unit test to check, if an object of the class "device" toggled to status "on" correctly. 

### test_toggle_status_off
Unit test to check, if an object of the class "device" toggled to status "on" correctly. 

### test_device_get_power_consumption_not_implemented
Error Test to check, if calling the abstract method get_power_consumption() throws a NotImplementedError.

### test_device_describe_device_not_implemented
Error Test to check, if calling the abstract method describe_device() throws a NotImplementedError.

### test_connectable_create
Unit test to check, if an object of the class "connectable" is created correctly. 

### test_connectable_connect
Unit test to check, if an object of the class "connectable" can be connected and if the ip and connected status are set correctly. 

### test_connectable_disconnect
Unit test to check, if an object of the class "connectable" can be disconnected and if the ip remains, while the status is set to "disconnected". 

### test_connectable_is_connected_disconnected
Unit test to check, if the "is_connected()" method for an object of the class "connectable" returns the correct status when the object is disconnected.

### test_connectable_is_connected_connected
Unit test to check, if the "is_connected()" method for an object of the class "connectable" returns the correct status when the object is connected.

### Subclasses
### test_light_create
Unit test to check, if an object of the class "light" is created correctly.

### test_light_get_power_consumption_on
Unit test to check, if the "get_power_consumption()" method for an object of the class "light" returns the correct power consumption based on brightness, status and base_power.

### test_light_get_power_consumption_off
Unit test to check, if the "get_power_consumption()" method for an object of the class "light" returns 0 when the light is off.

### test_light_describe_device
Unit test to check, if the "describe_device()" method for an object of the class "light" returns the correct description string.

### test_light_toggle_status_on
Unit test to check, if the "toggle_status()" method for an object of the class "light" correctly changes the status from "off" to "on".

### test_light_toggle_status_off
Unit test to check, if the "toggle_status()" method for an object of the class "light" correctly changes the status from "on" to "off".

### test_thermostat_create
Unit test to check if a Thermostat object is created correctly with all expected attributes: name, location, base_power, status, room_temperature, and target_temperature.

### test_set_target_temperature
Unit test to verify that the "set_target_temperature()" method correctly updates the target_temperature attribute of a Thermostat object.

### test_get_target_temperature
Unit test to verify that the "get_target_temperature()" method correctly returns the current target_temperature of a Thermostat object.

### test_thermostat_get_power_consumption_on
Unit test to check if the "get_power_consumption()" method calculates the correct power usage when the Thermostat is on. The power is based on base_power * |target_temperature - room_temperature|.

### test_thermostat_get_power_consumption_off
Unit test to check if the "get_power_consumption()" method returns 0 when the Thermostat is off.

### test_thermostat_connect
Unit test to verify that the "connect()" method correctly sets the connected status to True and updates the ip address of the Thermostat.

### test_thermostat_disconnect
Unit test to verify that the "disconnect()" method correctly sets the connected status to False without modifying the ip address.

### test_thermostat_describe_device_is_connected
Unit test to check if "describe_device()" returns the correct description for a Thermostat that is connected to a server.

### test_thermostat_describe_device_not_connected
Unit test to check if "describe_device()" returns the correct description for a Thermostat that is not connected to any server.

### test_thermostat_toggle_status_on
Unit test to verify that "toggle_status()" correctly changes the Thermostat’s status from off to on.

### test_thermostat_toggle_status_off
Unit test to verify that "toggle_status()" correctly changes the Thermostat’s status from on to off.

## Use of Generative AI