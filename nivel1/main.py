import sys
import numpy as np
mayor,menor =sys.version_info[:2]
print("Python",mayor>=3, " | Numpy cargado:",hasattr(np,"array"))

print(sys.version,"||",np.__version__)

angulos =[0,45,90]
total =0

for a in angulos:
    total = total + a

print(total)
