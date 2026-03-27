# 1. Test settings
test_settings ={'Theme':'dark',
'Notifications': 'enabled',
'volume': 'high'}      


def add_setting(setting_dict, setting_pair):
    # unpacking the key and value from the setting_pair tuple
    key, value = setting_pair  
    # changing key & values into lowercase to maintain consistency and avoid case sensitivity issues
    key = key.lower()
    value = value.lower()

    #checking the existance of key in the dictionary and adding key, value to a dictionary
    if key in setting_dict:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        setting_dict[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"


def update_setting(setting_dict, setting_pair):
    #unpacking key & value to the tuple
    key, value = setting_pair 
    # changing key & values into lowercase
    key = key.lower()
    value = value.lower()

    #checking the existance of key in the dictionary and adding key, value to a dictionary
    if key in setting_dict:
        setting_dict[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."  

def delete_setting(setting_dict, key):
    # changing key into lowercase
    key = key.lower()
    # checking if the key is exist and adding key, value to a dictionary
    if key in setting_dict:
        setting_dict.pop(key)
        return f"Setting '{key}' deleted successfully!"
    else:
        return f"Setting not found!" 

def view_settings(setting_dict):
    # checking if the dictionary is empty or not and returning the settings in a readable format
    if not setting_dict:
        return "No settings available."
    else:
        # creating a string to display the settings in a readable format
        result = "Current User Settings:\n"
        # iterating through the dictionary and adding each key-value pair to the result string
        for key, value in setting_dict.items():
            result += f"{key.capitalize()}: {value}\n"
        return result



    