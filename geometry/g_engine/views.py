from django.shortcuts import render
from . import get_shape, registry, unpacker
from .Mastermind import mastermind


def officer(request):
    context = {}
    if request.method == "POST":
        #i need a way to determine the shape selected to
        #be able to pass the necessary parameters into context
        
        try:
            data = request.POST
            shape_dict = registry.registry()
            
            Shapet = get_shape.Shape(data) or data['shape']
            context['shapex'] = Shapet 

        
            info = shape_dict[Shapet]

            context['dimensions'] = info['dimensions']
            context['parameters'] = info['parameters']

            has_dimensions = any(key.startswith('dim') for key in data.keys())
            if has_dimensions:
                
                solution = mastermind(data)
                packed = unpacker.unpack(data)

                context['parameter'] = packed['parameter']

                context['solution'] = solution
        
        except ValueError:
            raise ValueError('please make sure to fill in all the inputs')
        

    return render(request, 'g_engine/geometry.html', context= context)
