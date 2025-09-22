# %% import libs
import numpy as np
import scipy

# %% linear regression
"""
Try scipy.stats.linregress()"""

x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 5, 4, 5])
# Your code here...


# %% 1D interpolation
"""
Try scipy.interpolate.interp1d() to create an instance"""
x = np.arange(0, 10)
y = x**2
# Your code here...

# %% 2D interpolation
"""
Try scipy.interpolate.make_splrep() to create an instance"""
y = np.cos(x)
# You code here

