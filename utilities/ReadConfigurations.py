from configparser import ConfigParser

def read_configuration(category,key):
    config = ConfigParser()
    config.read("configurations/config.ini")  #path of file
    return config.get(category,key)
