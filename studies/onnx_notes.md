# onnx export

- mobilenet exports via torch.onnx without issues (dynamic axes for batch)
- the sklearn models export fine with skl2onnx
- entropy drift is pure numpy, would need a small custom op

weirdness: the svm pkl is much smaller than the onnx export for the
same model, seems like skl2onnx keeps extra trees around.
not a blocker, only worth it if we ever ship on mobile.
