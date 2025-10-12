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
This test case checks, if an object of the class "device" is created correctly. 

### test_device_toggle_status_on

### test_toggle_status_off

### test_device_get_power_consumption_not_implemented

### test_device_describe_device_not_implemented

### test_connectable_create

### test_connectable_connect

### test_connectable_disconnect

### test_connectable_is_connected_disconnected

### test_connectable_is_connected_connected



## Use of Generative AI