import numpy as np 
from abc import ABC
from inkjet_dither.dither import generate_bayer_matrix,generate_dithered_bitmap


class AbstractPattern(ABC):

    name = "AbstractPattern"

    def __init__(self,
        x0,
        x1,
        y0,
        y1
    ):
        self.x0 = x0
        self.x1 = x1
        self.y0 = y0
        self.y1 = y1
        self.tl = (x0,y1)
        self.tr = (x1,y1)
        self.bl = (x0,y0)
        self.br = (x1,y0)
        # raise NotImplemented

    @property
    def name(self):
        return self.name

    def _get_intensity(self,
        x,
        y,):
        raise NotImplemented
        

    def __call__(self,
        x:int,
        y:int):
        '''
        Use the Pattern object to get a value in range [0,1]
        '''
        raise NotImplemented

    def get_dither(self,
        dither_dim=4,
        inverse=True
    ):
        bayer_matrix = generate_bayer_matrix(dither_dim)
        dithered = generate_dithered_bitmap(
            self.x0,
            self.x1,
            self.y0,
            self.y1,
            self,
            bayer_matrix,
            inverse=inverse
        )
        return dithered
        

    def get_pattern(self):
        '''
        Get the undithered pattern for visual reference
        '''
        X = np.arange(self.x0,self.x1)
        Y = np.arange(self.y0,self.y1)

        xx, yy = np.meshgrid(X,Y)
        pattern = np.zeros((self.x1-self.x0,self.y1-self.y0))
        pattern[xx,yy] = self(xx,yy)
        return pattern

class WrappedPattern(AbstractPattern):
    name = "WrappedPattern"
    def __init__(self,
        wrapped_fn:callable,
        x0=0,
        x1=500,
        y0=0,
        y1=500,
        ):
        super().__init__(x0,x1,y0,y1)
        self.wrapped_fn = wrapped_fn

    def __call__(self,
        x:int,
        y:int):
        return self.wrapped_fn(x,y)
    

class LinearPattern(AbstractPattern):
    name="LinearPattern"
    def __init__(self,
        rotation=0,
        x0=0,
        x1=500,
        y0=0,
        y1=500,
        ):
        '''
        Define a gradient along a linear pattern.

        Args:
            rotation (float) : Rotation in radians for defining pattern
        '''
        super().__init__(x0,x1,y0,y1)
        self.rotation=rotation

        self.x_m = np.mean([self.x0,self.x1])
        self.y_m = np.mean([self.y0,self.y1])

        # Internal variables for min and max
        corners = [self._get_intensity(*var) for var in [self.bl,self.br,self.tl,self.tr]]
        self.min = np.min(corners)
        self.max = np.max(corners)

    def _normalize(self,
        intensity):
        '''
        Use known min and max to normalize to [0,1]
        '''
        return (intensity-self.min)/(self.max-self.min)

    def _get_intensity(self,
        x,
        y,
        ):
        i = (np.sin(self.rotation)*(y-self.y_m)+np.cos(self.rotation)*(x-self.x_m))
        return i

    def __call__(self,
        x:int,
        y:int):
        '''

        '''

        return self._normalize(self._get_intensity(x,y))




