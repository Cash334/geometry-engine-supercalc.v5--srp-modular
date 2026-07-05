#this module will unpack the request object
#the request object will come with parameters such as shape name, dimensions, operation eg. area
#for precision, the dimensions will be a dict for easier parsing since we dont want to guess their order
from . import dimensionsX
from . import dimparse

def unpack(data):
  
    shape = data.get('shape')
    parameter = data.get('par')

    dimensions = dimensionsX.dimX(data)
    dimensions = dimparse.parse(dimensions)

    packed = {
        'shape' : shape,
        'dimensions': dimensions,
        'parameter' : parameter
    }

    return packed