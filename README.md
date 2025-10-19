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
### Device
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

### Connectable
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
### Light
### Unit Tests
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

### Positive Tests
### test_light_positive_set_brightness_valid
Positive test to verify that updating brightness to a valid value correctly affects power consumption calculation.

### Negative Tests
### test_light_negative_extreme_brightness
Negative test to verify that the structure does not crash even with extremely high brightness.

### Boundary Tests
### test_light_boundary_brightness_zero
Boundary test to check that a Light with brightness set to 0 returns 0 power consumption.

### Error Tests
### test_light_error_missing_attribute
Error test to verify that a KeyError is raised when calling "get_power_consumption()" on a Light with deleted brightness attribute.


### Thermostat
### Unit Tests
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

### Positive Tests
### test_thermostat_positive_temperature_adjustment
Positive test to check that setting a new target temperature correctly updates the attribute and adjusts power consumption.

### Negative Tests
### test_thermostat_negative_extreme_temperature
Negative test to verify that the structure does not crash even with extremely high temperature difference .

### Boundary Tests
### test_thermostat_boundary_high_temperature_difference
Boundary test to verify correct power consumption calculation with a high temperature difference of 40 degrees.

### Error Tests
### test_thermostat_error_missing_temperature_attribute
Error test to check that a KeyError is raised when the target_temperature attribute is missing from a Thermostat object.


### Camera
### Unit Tests
### test_camera_create  
Unit test to verify that creating an object of the class Camera correctly assigns the expected attribute values such as name, location, base_power, status, resolution, and ip.

### test_camera_get_power_consumption_on  
Unit test to check that the method "get_power_consumption" correctly returns the power consumption when the camera is turned on.

### test_camera_get_power_consumption_off 
Unit test to ensure that the method "get_power_consumption" returns 0 when the camera is turned off.

### test_camera_connect 
Unit test to verify that the method "connect" correctly sets connected to True and assigns the provided ip address.

### test_camera_disconnect
Unit test to check that the method "disconnect" sets connected to False while keeping the ip value unchanged.

### test_camera_describe_device_low_res_disconnected 
Unit test to ensure that the method "describe_device" correctly identifies a low resolution sensor and indicates that the camera is disconnected.

### test_camera_describe_device_medium_res_connected  
Unit test to check that the method "describe_device" returns the correct description for a medium resolution sensor that is currently connected to a specific server.

### test_camera_describe_device_high_res_off
Unit test to verify that the method "describe_device" correctly identifies a high resolution sensor that is turned off and disconnected.

### test_camera_toggle_status_on 
Unit test to check if the method "toggle_status" correctly changes the status of the camera from off to on.

### test_camera_toggle_status_off 
Unit test to check if the method "toggle_status" correctly changes the status of the camera from on to off.

### Positive Tests
### test_camera_positive_connection_flow
Positive test to verify that connecting a Camera to a server updates the connection status and reflects correctly in the device description.

### Negative Tests
### test_camera_negative_low_resolution
Negative test to verify that a Camera with negative resolution_factor correctly calculates power and does not crash right away even if resolution negative.

### Boundary Tests
### test_camera_boundary_resolution_five
Boundary test to check that a resolution_factor of exactly 5 is correctly classified as medium resolution.

### Error Tests
### test_camera_error_invalid_method
Error test to verify that calling a non existent method on a Camera object raises a NotImplementedError.

### SmartHouseManagement
### Unit Tests
### test_shm_calculate_total_power_consumption
Unit test to check that the method "calculate_total_power_consumption()" correctly gets the total power consumption of all devices.

### test_shm_calculate_total_power_consumption_lights
Unit test to check that the method "calculate_total_power_consumption()" with search_type=sm.Light correctly gets the total power consumption of all lights.

### test_shm_calculate_total_power_consumption_thermostats
Unit test to check that the method "calculate_total_power_consumption()" with search_type=sm.Thermostat correctly gets the total power consumption of all thermostats.

### test_shm_calculate_total_power_consumption_cameras
Unit test to check that the method "calculate_total_power_consumption()" with search_type=sm.Camera correctly gets the total power consumption of all cameras.

### test_shm_get_all_device_description_filter_type_light
Unit test to check that the method "get_all_device_description()" with search_type=sm.Light correctly returns description of all lights.

### test_shm_get_all_device_description_filter_type_camera
Unit test to check that the method "get_all_device_description()" with search_type=sm.Camera correctly returns description of all cameras.

### test_shm_get_all_device_description_filter_type_thermostat
Unit test to check that the method "get_all_device_description()" with search_type=sm.Thermostat correctly returns description of all thermostats.

### test_shm_get_all_device_description_filter_room_dining
Unit test to check that the method "get_all_device_description()" with search_room="Dining Room" correctly returns descriptions of all devices in "Dining Room".

### test_shm_get_all_device_description_filter_room_living
Unit test to check that the method "get_all_device_description()" with search_room="Living Room" correctly returns descriptions of all devices in "Living Room".

### test_shm_get_all_device_description_filter_room_bed
Unit test to check that the method "get_all_device_description()" with search_room="Bedroom" correctly returns descriptions of all devices in "Bedroom".

### test_shm_get_all_device_description_filter_room_and_type
Unit test to check that the method "get_all_device_description()" correctly returns all devices of specific type and in a specific room. In this case we chose search_type=sm.Light and search_room="Living Room".

### test_shm_get_all_device_description_filter_room_not_exist
Unit test to check that, if the given room doesn't exist(in this case search_room="Attic"), the method "get_all_device_description()" returns an empty list.

### test_shm_get_all_connected_devices
Unit test to check that the mothod "get_all_connected_devices()" with ip=None returns all devices currently connected and have status on.

### test_shm_get_all_connected_devices_filter_by_ip
Unit test to check that the mothod "get_all_connected_devices()" with an given ip adress, in this case ip='10.0.0.1', returns all devices currently connected to the given ip adress and have status on.

## Use of Generative AI