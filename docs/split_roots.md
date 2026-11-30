# Split mask into individual roots

Every mask is split into individual roots with connected component labeling from
SciPy ([`scipy.ndimage.label`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.ndimage.label.html);
Virtanen et al., 2020).
Root pixels that touch each other are treated as one root: labeling gives all of them the
same number, and the next set of touching pixels the next number. Tiny specks are dropped.
Each remaining root is then cut out of the mask and measured on its own.

## What counts as one root

Two root pixels belong to the same root when you can walk from one to the other through
root pixels, stepping up, down, left, or right. Diagonal steps do not count.

```
mask                 labels
1 1 0 0 0 0          1 1 0 0 0 0
1 1 0 0 1 0          1 1 0 0 2 0
0 0 1 0 1 0          0 0 3 0 2 0
0 0 0 0 1 1          0 0 0 0 2 2
0 1 0 0 0 0          0 4 0 0 0 0
```

The pixel labeled 3 touches the pixels labeled 1 only at a corner, so it is a separate
root.

Two consequences:

- Roots that touch only at a corner are measured as separate roots.
- Roots that touch or cross along an edge are connected, and are measured as one root.

## Small specks are dropped

Anything with fewer than `min_root_size` pixels of area is ignored, so small specks in a
mask are not measured as roots. The default is 50.
Set it with `--min-root-size` on the command line or `Config(min_root_size=...)` in Python.

This threshold is in pixels, not millimeters, so the physical size it removes depends on
image resolution. At 300 DPI, 50 pixels is about 0.36 mm². At 150 DPI it is about 1.43 mm².
Adjust it when your images are not at 300 DPI.

A root can also be dropped later for being too short. That filter is in millimeters and
is described in [Measure each root](measure_roots.md).

## Each root is measured on its own

Each root is cut out as a rectangle around it, with a small margin. Any part of another
root that falls inside that rectangle is removed from the cutout. A neighboring root
therefore never affects the measurements of another.

## References

Virtanen, P., Gommers, R., Oliphant, T. E., et al. (2020). SciPy 1.0: fundamental
algorithms for scientific computing in Python. *Nature Methods*, 17(3), 261-272.
https://doi.org/10.1038/s41592-019-0686-2

---

← [Input masks](input_masks.md) · [Overview](index.md) · [Measure each root](measure_roots.md) →
