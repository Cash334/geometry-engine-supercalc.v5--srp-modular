from . import unpacker, dispatcher

#this is shapes_calculator V5.0 -geometry engine 
#it is going to be a web version of my supercalculator
#it is going to adopt a modular structure and strict SRP adherence

#proposed structure;
#views.py - mastermind(view)- this is the orchestrator view, it only deals with requests and repsonses
#services.py will receive the directions from mastermind and then call the responsible kernel 


def mastermind(data):
            
        unpacked = unpacker.unpack(data)
        dispatch = dispatcher.dispatch(unpacked)

        return dispatch