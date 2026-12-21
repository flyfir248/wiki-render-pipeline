# compose2d green fix (7 Dec)
compose2d.load_rgba chroma-keyed every fully opaque layer, so solid backgrounds with natural greens (moss, grass, rainforest) came out grey.
It now keys only a real green screen (more than 1% of pixels with G - max(R,B) > 0.45).
All packages here carry the fixed tools/compose2d.py. For Wright and Kola (finished on the laptop), copy compose2d_latest.py over tools\compose2d.py and re-run `make_short.py proj\spec.json final` if any grass or foliage looks grey.
