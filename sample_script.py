import numpy as np
import sys
from inkjet_dither.patterns import LinearPattern, WrappedPattern


# Image Dimensions
width = 1500
height = 1500

# Can create custom functions for wrapping
gaussian = lambda x, y: np.exp(-((x - 750)**2 + (y - 750)**2) / 350000)

lp = LinearPattern(rotation=np.pi/4,x1=width,y1=height)
gp = WrappedPattern(wrapped_fn=gaussian,x1=width,y1=height)

# dither_number**2 is how many color bands CAN exist
# Need to sensibly match to the pattern of interest
# For inkjet, inverse is default True (black is spray, white is no spray)
for dither in [2,4,8,16]:
    for pattern in [lp,gp]:
        img = pattern.get_dither(dither_dim=dither,inverse=True)
        img.save(f"{pattern.name}_dither-{dither}.bmp","BMP")