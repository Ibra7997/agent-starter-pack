## 2024-05-24 - String.fromCharCode.apply replaces O(N) Loop
**Learning:** In audio processing loops involving base64 conversion from ArrayBuffers, a naive byte-by-byte loop concatenation (`for (let i = 0; i < len; i++) binary += String.fromCharCode(bytes[i]);`) becomes a severe performance bottleneck.
**Action:** Replace byte-by-byte looping with `String.fromCharCode.apply(null, chunk)` in order to process large arrays substantially faster, improving real-time audio string-conversion latency.
