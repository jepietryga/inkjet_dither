# Inkjet Dither
Inkjet printers using a single ink can only print in binary (1/0, yes/no) but need to be able to print concentration gradients across large chip substrates to vary concentration.

To handle this, concentration can instead be split into 'dither' patterns where dithering enables a creation of gradient using just 1/0 pixels. 
By achieving correct dither per pen well, the pen arrays can sufficiently make their concentration gradients.

This library serves to help create dither patterns by allowing any intensity function with values 0-1 to be dithered across a square. These patterns can be saved as .bmp and used in inkjet printers.
