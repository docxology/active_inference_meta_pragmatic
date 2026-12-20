# Maintaining manuscript assets

Use the [asset guide](README.md) to identify the configured cover, vector files
and HTML stylesheet. Preserve the retained edition’s files and receipts. For a
new asset version, check the PNG/PDF/SVG files against the recorded producer and
source inputs, update their provenance hashes, and keep the cover path and alt
text in the [manuscript configuration](../config.yaml) aligned with the PNG.

Use the [pinned rendering procedure](../../rendering_pipeline.md) in an isolated
checkout for changes to consumed assets or styling. The adapter’s source
receipt records the asset directory, and the PDF styling lives in the
[preamble](../preamble.md). Check their respective output editions.
