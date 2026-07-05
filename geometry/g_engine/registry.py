from . import kernel3d, kernel2d

def registry():
    registry_dict  = {
            'sphere' : {'func' :kernel3d.sphere,
                        'parameters' : ['surface area','volume'],
                        'dimensions' : ['radius']},
            'cube' : {'func' : kernel3d.cube,
                    'parameters' : ['surface area', 'volume'],
                    'dimensions' : ['side']},
            'cuboid' : {'func': kernel3d.cuboid,
                        'parameters' : ['surface area','volume'],
                        'dimensions' : ['length','width','height']},
            'hemisphere' : {'func' : kernel3d.hemisphere,
                            'parameters' : ['surface area','volume'],
                            'dimensions' : ['radius']},
            #####2d kernel############
            'circle' : {'func' :kernel2d.circle,
                        'parameters' : ['area','circumference'],
                        'dimensions' : ['radius']},
            'triangle' : {'func' : kernel2d.triangle,
                        'parameters': ['area'],
                        'dimensions' : ['base','height']},
            'square' : {'func' : kernel2d.square,
                        'parameters' : ['area','perimeter'],
                        'dimensions' : ['side']},
            'semiCircle' : {'func' : kernel2d.semiCircle,
                            'parameters' : ['area', 'perimeter'],
                            'dimensions' : ['radius']},
            'rectangle' : {'func': kernel2d.rectangle,
                        'parameters' : ['area','perimeter'],
                        'dimensions': ['length', 'width']},
            'pyramid' : {'func' : kernel3d.pyramid,
                         'parameters' : ['surface area','volume'],
                         'dimensions' : ['base','width','height']}
            #more soon
        }
    
    return registry_dict