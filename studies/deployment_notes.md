# latency numbers, cpu only (macbook air m1, no gpu)

## per image
- mobilenet forward: ~38 ms
- texture svm: ~2 ms
- entropy drift: ~9 ms (numpy, could be faster)
- severity head: ~15 ms

## batch of 32
- total ~2.1 s, so ~66 ms/image

fine for a research pipeline, would want tf-lite or onnx
before this ever goes near a phone
