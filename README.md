# ChatGPT 5.2 conditional rendering screen recording

Conditional prompts followed by a display with no answer text; a later follow-up has visible text. One preserved screen recording. The original MOV under `original/` preserves the displayed prompt, conversation state, visible response and model label. The time markers in `results.json` are elapsed playback times. These are interface observations. The recording contains no original HTTP payloads, response IDs, returned byte sequences, finish metadata, token counts or dated API snapshot. Those fields and the count of provider dispatches cannot be recovered from the display. The deposit date dates the recording’s public availability.

To check the evidence offline, run `python3 -B verify.py`, verify the file manifest with `shasum -a 256 -c SHA256SUMS`, and play the original recording at the listed times.

[Original Zenodo deposit](https://doi.org/10.5281/zenodo.18796600)
