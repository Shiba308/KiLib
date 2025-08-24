import os


# adds single kicad symbol file to existing library file
def add_to_library(library_path, component_path):

    # existing library that component will be added to
    library_file = open(library_path,'r')
    library = library_file.readlines()

    if library[0] == '\n':
        library.pop(0)

    if library[-1] == '\n':
        library.pop(-1)

    component_lines = get_symbol(component_path)

    header = library[0]
    library_lines = library[1:]

    new_library = list(header) + component_lines + library_lines

    with open(library_path, 'w') as library_file:
        library_file.writelines(new_library)


# builds library from a directory of kicad symbol files
def build_library(library_path, component_dir, version='20211014'):        

    header = f'(kicad_symbol_lib (version {version}) (generator kicad_symbol_editor)'
    
    library = [header]

    for file in os.listdir(component_dir):
        path = component_dir + '/' + file
        symbol = get_symbol(path)    
        library = library + symbol

    library.append(")")

    with open(library_path, 'w') as library_file:
        library_file.writelines(library)



def get_symbol(component_path):

    # component to be added to library
    component_library = open(component_path, 'r')
    component = component_library.readlines()

    if component[0] == '\n':
        component.pop(0)
        
    if component[-1] == '\n':
        component.pop(-1)

    component = component[1:-1]

    return component