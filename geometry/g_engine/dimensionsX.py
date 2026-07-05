#this will obtain dimensions from the request object

def dimX(data):

    extracted = {}
    for key,value in data.items():
        if key.startswith('dim_'):
            dimension = key.replace('dim_','') #eg. dim_radius = radius
            extracted[dimension] = value #thus extracted['radius'] = value (from 'dim_radius')
            
    if not extracted:
        raise ValueError('no dimensions were found')

    return extracted