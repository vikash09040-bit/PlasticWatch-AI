# Model card and prototype limitations

- Model: Ultralytics YOLOv8n pretrained on COCO.
- Inference trigger: report submission.
- Confidence threshold in app: 0.25.
- App retains selected classes: bottle, cup, bowl, wine glass.
- This is not a plastic-waste-specific model.
- Likely gaps: wrappers, bags, thin films, small/occluded litter and non-COCO waste categories.
- False positives are possible.
- Model confidence is not the same as accuracy.
- No precision/recall benchmark has been established for the team's local use case.
- Waste severity is selected by the reporter.
- Cleanup review is a human comparison of before/after photos, not automatic proof.
- Storage is local SQLite plus local uploads; no shared production deployment is included.
