import sys
from library import *

if __name__ == "__main__":
    
    library_path = sys.argv[1]  
    component_dir = sys.argv[2]  

    build_library(library_path, component_dir)