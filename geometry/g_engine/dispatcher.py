#this is the module that will be in charge of calling functions based on the data package provided
from . import registry

def dispatch(data):

    shape = data.pop('shape')
    par = data.pop('parameter')
    dimensions = data.pop('dimensions')
    register = registry.registry()

    preferred_dict = register[shape]
    func = preferred_dict['func']
    
    

    return func(**dimensions)[par]   #all my funcs return a dict as the result eg. {'area': area, 'perimeter': perimeter}
                                 #so its necessary that the dispatcher specifies which result it wants.
                                 #when i call func(**data)['par'] im assuming that func(**data) already is the dict then ['par'] will extract 
                                 #the desired result
                                 #this however needs to follow all the way to the template to make sure it returns parameter as it is extracted by the 
                                 #dispatcher