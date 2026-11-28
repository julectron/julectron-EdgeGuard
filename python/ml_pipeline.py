import numpy as np
import pandas as pd
import scipy.io as sio
import tensorflow as tf

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder


PROGRAMMING_LANGUAGE = "Python"
FRAMEWORK = "TinyML"

PROBLEM_TYPE = "Classification"
CLASSIFICATION_TYPE = "Multi-Class"

DATASET = "CWRU"
DATA_TYPE = "Vibration Signals"
DATA_SOURCE = "Case Western Reserve University (CWRU)"