"""
======================================================
Julectron EdgeGuard - Machine Learning Pipeline
======================================================

Project Phase: TinyML Architecture Design
Status: Data loading and validation completed.

Design Philosophy:
I prefer to design the architecture conceptually (on paper) before implementing it in code. 

Current Progress:
- Essential libraries imported.
- Problem defined (Multi-Class Classification).
- Input data type and source identified (CWRU Vibration Signals).
"""

# ==========================================
# Essential Libraries
# ==========================================
import numpy as np
import pandas as pd
import scipy.io as sio
import tensorflow as tf

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# ==========================================
# Problem Specifications
# ==========================================
PROGRAMMING_LANGUAGE = "Python"
FRAMEWORK = "TinyML"

PROBLEM_TYPE = "Classification"
CLASSIFICATION_TYPE = "Multi-Class"

DATASET = "CWRU"
DATA_TYPE = "Vibration Signals"
DATA_SOURCE = "Case Western Reserve University (CWRU)"