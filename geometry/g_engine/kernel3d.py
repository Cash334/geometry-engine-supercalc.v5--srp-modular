#this will be the kernel for 3d shapes in the app
import math
pi = math.pi

def cube(side):
    s_area = (6*(side**2))
    volume = (side**3)

    return {
        'surface area': s_area,
        'volume' : volume
    }

def cuboid(length,width,height):
    s_area = (
        (((length*width)*2) + ((length*height)*2) + ((width*height)*2))
    )

    volume = (length*width*height)

    return {
        'surface area' : s_area,
        'volume' : volume
    }

def sphere(radius):
    s_area = ((4)*(pi*(radius**2)))
    volume = ((4/3)*(pi)*(radius**3))

    return {
        'surface area': s_area,
        'volume' : volume
    }

def hemisphere(radius):
    fs_area = sphere(radius)['surface area']
    s_area = 0.5*fs_area

    fvolume = sphere(radius)['volume']
    volume = 0.5*fvolume

    return {
        'surface area' : s_area,
        'volume' : volume
    }

def pyramid(base,width,height):
    volume = ((1/3)*(base*width)*(height))
    diag = (((base**2)+(width**2))**(0.5))
    slant = ((((0.5*diag)**2)+(height**2))**0.5)
    face_height1 = ((slant**2)-((0.5*width)**2))**0.5
    face_height2 = ((slant**2)-((0.5*base)**2))**0.5

    faces_i = (2*((0.5*base)*(face_height2)))
    faces_ii = (2*((0.5*width)*(face_height1)))
    base_a = base * width

    s_area = (faces_i + faces_ii + base_a)
    
    return {
        'surface area' : s_area,
        'volume' : volume
    }


#i will include a pyramid later when im finishing it up