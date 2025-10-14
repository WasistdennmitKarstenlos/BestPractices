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

## Use of Generative AI