from configparser import ConfigParser
import json
import os


def read_configuration(category,key):
    config = ConfigParser()
    config.read("configurations/config.ini")
    return config.get(category,key)
'''
@staticmethod
def read_json(file_name):
        file_path = os.path.join(os.path.dirname(__file__), '..', 'Configurations', file_name)
        with open(file_path, 'r') as file:
            return json.load(file)'''