# Hackathon submission text — PlasticWatch AI

## Project title
PlasticWatch AI — Location-aware litter reporting, repeat-hotspot tracking and cleanup follow-up

## One-line pitch
PlasticWatch AI turns a litter photo into a timestamped location report, surfaces recurring problem spots, and keeps before/after cleanup evidence together for human review.

## Problem statement
In campuses and neighbourhoods, litter can repeatedly accumulate at the same shared spaces. Reports may be scattered across chats or verbal complaints, making it difficult to understand which locations recur and what follow-up happened after cleanup. A focused, consistent record linking a photo, location, timestamp and cleanup review can help local teams organise their response.

## Proposed solution
PlasticWatch AI provides a simple reporting and follow-up workflow. Users upload a photo, record the campus/community zone and area type, and select a visible waste level. The system saves the report with a timestamp in a local database. A dashboard groups reports by location, shows open/cleaned status and suggests review priority based on recurrence and reported severity. A cleanup-review screen stores an after-photo and a human-entered note. The integrated pretrained YOLOv8n model can flag selected common objects such as bottles and cups, while the person remains responsible for reviewing the result.

## Innovation / differentiator
The prototype focuses on the workflow around recurring locations, not only one-time object detection: each report is connected to a place, timeline, repeat count and cleanup follow-up. This can help a campus pilot move from scattered reports to a reviewable location history.

## Current implementation
- Streamlit interface with New Waste Report, Hotspot Dashboard and Cleanup Review.
- SQLite report storage and local image uploads.
- Pretrained YOLOv8n/COCO inference for selected classes (`bottle`, `cup`, `bowl`, `wine glass`).
- Annotated detection preview and detected-object table.
- Repeat-location aggregation and rule-based suggested review priority.
- Before/after photo storage for human review.

## Technology stack
Python, Streamlit, Ultralytics YOLOv8n, PyTorch, Pillow, Pandas, SQLite.

## Expected impact
A campus or residential-community pilot can test whether a consistent location history helps identify recurring litter spots, improve report completeness and make cleanup follow-up easier to review. The prototype is intended to support sanitation teams, not replace them.

## Limitations and responsible claims
The current YOLOv8n model is pretrained on COCO and is not specifically trained for plastic litter. It may miss wrappers, bags, films and small/occluded waste, and may produce false positives. Confidence scores are not verified accuracy metrics. Waste level is reporter-assessed. Before/after photos support human review and do not automatically prove cleanup. The current prototype stores data locally and is not a deployed multi-user municipal system.

## Future work
1. Collect and label diverse campus litter images with appropriate permissions.
2. Fine-tune and evaluate a waste-specific detector with a held-out test set.
3. Report precision, recall and class-wise performance only after evaluation.
4. Add map coordinates, user authentication and secure shared hosting.
5. Pilot with campus sanitation staff and measure report completeness and follow-up time.

## Team
NOVA MINDS — Vikash Kumar Singh, Nitin Kumar, Ratnesh Kumar.

## Links to add before submission
- GitHub repository: [PASTE PUBLIC REPOSITORY URL]
- Prototype demo video: [PASTE VIEWABLE VIDEO URL]
