## 2024-07-04 - Optimize ArrayBuffer to base64 conversion
**Learning:** Byte-by-byte string concatenation in frontend audio processing (like converting ArrayBuffer to base64) is a severe bottleneck. Using chunked processing with `String.fromCharCode.apply(null, chunk)` prevents slow execution speeds and stack overflow errors while maintaining functionality. Avoiding `Array.from(chunk)` reduces garbage collection overhead.
**Action:** Implemented chunked ArrayBuffer to base64 conversion in `agent_starter_pack/frontends/adk_live_react/frontend/src/utils/audio-recorder.ts`.
