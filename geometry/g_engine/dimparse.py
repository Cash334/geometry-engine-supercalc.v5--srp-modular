#parses dimensions
#obtains dimensions from dimensionsX
def parse(dims):
    
    for key, value in dims.items():
        try:
            dims[key] = float(value)

        except ValueError:
            raise ValueError(f"{key} must be a number")

    return dims