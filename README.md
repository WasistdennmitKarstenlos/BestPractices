# Smart House
This software allows managing your smart home. 


## Objects and Functions
### Parent Classes

### Devices
#### Light
#### Camera 
#### Thermostat

### Smart House Management


# Testing
## Testing Strategy
Our testing strategy revolves around the following classes:  

- Parent Classes
    - Device
    - Connectable
- Subclasses
    - Light
    - Thermostat
    - Camera
- Smart Home Class


We will employ the following test types: 
- Unit Tests: Test individual methods of each class in isolation. 
- Positive Tests: We test that the system behaves as expected with valid inputs. 
- Negative Tests: We test that the system behaves as expected with invalid inputs. 
- Boundary Tests: We test the edges of valid input ranges. (ex: brightness > 100)
- Error Tests: We test if the system triggers exceptions where expected. 


We do:
- ... not use external frameworks
- ... collect the execution time of our tests
- ... provide the functionality to run only selected tests using the --select pattern parameter



- Measure execution time and print pass, fail, error.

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


## Use of Generative AI