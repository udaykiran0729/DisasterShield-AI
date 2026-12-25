# DECISIONS
D1 Classify annotated xBD buildings (no raw-image detection)
D2 Priority = damage + injuries + trapped + urgency + incident age; verification status as flag
D3 Siamese MobileNetV2 vs post-only CNN baseline; Grad-CAM; CNN-ViT optional
D4 Citizen reports stored separately from AI predictions
D5 SDG 13 kept in abstract; confirm with guide
D6 xBD data kept outside repo at C:\xbd_data; challenge sets are not event-separated, so we split by event ourselves
