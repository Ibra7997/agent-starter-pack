## 2024-05-18 - Fast ArrayBuffer to base64 conversion
**Learning:** In frontend audio processing, converting `ArrayBuffer` to `base64` via a byte-by-byte string concatenation loop (`binary += String.fromCharCode(bytes[i])`) causes severe execution bottlenecks. `String.fromCharCode.apply(null, chunk)` is significantly faster, but cannot be run on the entire buffer at once without risking stack overflow.
**Action:** Use chunked processing (e.g. 32768 bytes per chunk) with `String.fromCharCode.apply` when converting large `ArrayBuffer` objects to `base64`.
