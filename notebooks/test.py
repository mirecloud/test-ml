import sys
print(sys.executable)          # montre quel Python exécute le notebook
sys.path.insert(0, "../src")   # permet de trouver crimezones dans src/

import joblib
import numpy as np
from sklearn.cluster import KMeans

from crimezones import data