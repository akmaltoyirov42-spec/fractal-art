# fractal art with python

fractals are those infinitely-detailed shapes that come from repeating a tiny bit of math over and over. i always assumed they'd be hard to make — turns out you can draw the famous **Mandelbrot set** in about 10 lines of numpy. so i did, and then played with **Julia sets** too.

the whole thing runs on one simple rule: take a point, do `z = z*z + c` again and again, and see if it blows up to infinity or stays small. that single line makes all of this. 👇

## the mandelbrot set

![mandelbrot](images/mandelbrot.png)

that black blob is the actual "set" — the colors around it show how *fast* the outside points escape to infinity.

## julia sets

same idea, but `c` is a fixed constant. every value of `c` gives a totally different shape:

![julia 1](images/julia_1.png)

![julia 2](images/julia_2.png)

## how it works (the short version)

- every pixel is treated as a **complex number**
- you repeat `z = z*z + c` a bunch of times
- if `z` stays small → the point is *in* the set (drawn dark)
- if `z` shoots off → color it by *how quickly* it escaped

the one thing that makes it fast: doing the whole image at once with numpy arrays instead of looping over each pixel one by one.

## run it

```bash
git clone https://github.com/akmaltoyirov42-spec/fractal-art.git
cd fractal-art
pip install -r requirements.txt

python fractals.py          # saves the images into images/
# or open explore.ipynb to play with your own values of c
```

## what's next

- zoom into the edge of the mandelbrot set (that's where the infinite detail lives)
- make an animation that slowly changes `c` so the julia set morphs
- add a Burning Ship fractal (same idea, tiny tweak to the formula)
- color it with a smooth gradient instead of integer escape counts
