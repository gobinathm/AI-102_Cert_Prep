"""
AI-102 Domain 4 Demo: Implement Computer Vision Solutions
---------------------------------------------------------
Demonstrates:
- Azure Vision in Foundry Tools: image analysis (caption, tags, objects, OCR)
- Custom Vision: classification vs. object detection workflow
- Spatial Analysis and Video Indexer (conceptual)

Runs in SIMULATION MODE if environment variables are not set.
No Azure account required to learn from this demo.

Prerequisites (real mode):
    pip install azure-ai-vision-imageanalysis azure-cognitiveservices-vision-customvision
    pip install azure-identity

Environment variables:
    VISION_ENDPOINT=https://your-vision.cognitiveservices.azure.com
"""

import os

SIMULATION_MODE = not os.environ.get("VISION_ENDPOINT")


# ──────────────────────────────────────────────────────────────
# Simulated API Responses
# ──────────────────────────────────────────────────────────────
SIMULATED_ANALYSIS = {
    "caption": {
        "text": "a technician inspecting a circuit board on a workbench",
        "confidence": 0.923
    },
    "tags": [
        {"name": "electronics", "confidence": 0.98},
        {"name": "circuit board", "confidence": 0.96},
        {"name": "technician", "confidence": 0.91},
        {"name": "indoor", "confidence": 0.88},
        {"name": "workbench", "confidence": 0.85}
    ],
    "objects": [
        {"name": "circuit board", "confidence": 0.95,
         "bounding_box": {"x": 120, "y": 80, "w": 340, "h": 220}},
        {"name": "person", "confidence": 0.88,
         "bounding_box": {"x": 50, "y": 30, "w": 180, "h": 380}},
        {"name": "magnifier", "confidence": 0.79,
         "bounding_box": {"x": 280, "y": 200, "w": 80, "h": 60}}
    ],
    "ocr": {
        "blocks": [
            {"lines": [
                {"text": "PCB-2024-REV-B", "confidence": 0.99},
                {"text": "SERIAL: SN-789012", "confidence": 0.98},
                {"text": "MAX TEMP: 85°C", "confidence": 0.97}
            ]}
        ]
    }
}

SIMULATED_CUSTOM_VISION_EVAL = {
    "model_type": "object_detection",
    "iterations": [
        {
            "name": "Iteration1",
            "status": "Completed",
            "precision": 0.78,
            "recall": 0.71,
            "mean_average_precision": 0.74,
            "classes": {
                "scratch": {"precision": 0.82, "recall": 0.75},
                "dent": {"precision": 0.79, "recall": 0.68},
                "discoloration": {"precision": 0.73, "recall": 0.70}
            }
        }
    ]
}


# ──────────────────────────────────────────────────────────────
# 1. Image Analysis
# ──────────────────────────────────────────────────────────────
def demo_image_analysis():
    """
    AI-102 Key Features to Know:
    - Caption: one-sentence description of entire image
    - Dense captions: multiple captions for image regions
    - Tags: content labels with confidence scores
    - Objects: detected objects with bounding boxes
    - OCR (Read API): extract printed AND handwritten text
    - People: detect people's locations (NOT identity — that's Face API)
    """
    print("\n--- Image Analysis Demo ---")

    if SIMULATION_MODE:
        result = SIMULATED_ANALYSIS
        print("[SIMULATION] Analyzing image: 'factory_inspection.jpg'")
        print(f"  ✓ Caption: '{result['caption']['text']}' "
              f"(confidence: {result['caption']['confidence']:.2f})")

        print("\n  Tags (ordered by confidence):")
        for tag in result["tags"]:
            bar = "█" * int(tag["confidence"] * 10)
            print(f"    {tag['name']:<20} {bar} {tag['confidence']:.2f}")

        print("\n  Detected Objects:")
        for obj in result["objects"]:
            bb = obj["bounding_box"]
            print(f"    {obj['name']:<20} confidence={obj['confidence']:.2f} "
                  f"  bbox=[x:{bb['x']}, y:{bb['y']}, w:{bb['w']}, h:{bb['h']}]")

        print("\n  OCR — Extracted Text:")
        for block in result["ocr"]["blocks"]:
            for line in block["lines"]:
                print(f"    '{line['text']}' (confidence: {line['confidence']:.2f})")

        print("\n[EXAM NOTE] OCR handles BOTH printed AND handwritten text in one call")
        print("[EXAM NOTE] 'Objects' detects location; Azure AI Face API identifies people (requires approval)")
        return

    # Real Azure mode
    from azure.ai.vision.imageanalysis import ImageAnalysisClient
    from azure.ai.vision.imageanalysis.models import VisualFeatures
    from azure.identity import DefaultAzureCredential

    client = ImageAnalysisClient(
        endpoint=os.environ["VISION_ENDPOINT"],
        credential=DefaultAzureCredential()
    )

    result = client.analyze_from_url(
        image_url="https://learn.microsoft.com/azure/ai-services/computer-vision/media/overview-how-it-works/vision-overview.png",
        visual_features=[
            VisualFeatures.CAPTION,
            VisualFeatures.TAGS,
            VisualFeatures.OBJECTS,
            VisualFeatures.READ
        ]
    )

    print(f"  Caption: {result.caption.text} ({result.caption.confidence:.2f})")
    for tag in result.tags.list[:5]:
        print(f"  Tag: {tag.name} ({tag.confidence:.2f})")


# ──────────────────────────────────────────────────────────────
# 2. Custom Vision — Classification vs Detection
# ──────────────────────────────────────────────────────────────
def demo_custom_vision_concepts():
    """
    AI-102 Key Decision: Classification vs. Object Detection

    Classification: "What type is this image?" → one label per image
    Object Detection: "Where are objects in this image?" → bounding boxes

    Exam scenarios:
    - "Classify product type" → Classification
    - "Detect and locate defects on circuit board" → Object Detection
    - "Count items on shelf" → Object Detection
    """
    print("\n--- Custom Vision: Classification vs Detection ---")

    print("\n  CLASSIFICATION MODEL:")
    print("  Input: Product image (640x480)")
    print("  Output: {'label': 'circuit_board_type_A', 'probability': 0.94}")
    print("  Use when: You need to know WHAT the image is")

    print("\n  OBJECT DETECTION MODEL:")
    print("  Input: Factory floor image")
    print("  Output:")
    for obj in SIMULATED_CUSTOM_VISION_EVAL["iterations"][0]["classes"].items():
        cls_name, metrics = obj
        print(f"    {cls_name}: {{bounding_box: [x,y,w,h], "
              f"precision: {metrics['precision']:.2f}, recall: {metrics['recall']:.2f}}}")
    print("  Use when: You need to know WHERE objects are in the image")

    print("\n--- Model Evaluation Metrics ---")
    iteration = SIMULATED_CUSTOM_VISION_EVAL["iterations"][0]
    print(f"  Overall Precision: {iteration['precision']:.2f}")
    print(f"  Overall Recall: {iteration['recall']:.2f}")
    print(f"  Mean Average Precision (mAP): {iteration['mean_average_precision']:.2f}")

    print("\n  [EXAM NOTE] Interpreting Precision vs Recall:")
    print("  High Precision, Low Recall:")
    print("    → Model is CONSERVATIVE — when it predicts a defect, it's usually right")
    print("    → But it MISSES many actual defects (false negatives)")
    print("    → Fix: lower confidence threshold, add more defect training images")
    print()
    print("  Low Precision, High Recall:")
    print("    → Model FINDS most defects but generates many FALSE ALARMS")
    print("    → Fix: raise confidence threshold, add diverse negative examples")

    print("\n--- Custom Vision Workflow (No Azure Needed to Understand) ---")
    workflow_steps = [
        ("Create project", "Select: Classification OR Object Detection"),
        ("Choose domain", "'General', 'Food', 'Retail', etc. — affects base model"),
        ("Upload images", "Min 50 images per class for classification"),
        ("Label images", "For detection: draw bounding boxes around each object"),
        ("Train", "Quick Training (minutes) OR Advanced Training (hours)"),
        ("Evaluate", "Review Precision, Recall, AP metrics"),
        ("Publish", "Creates a prediction endpoint URL + iteration name"),
        ("Consume", "Call prediction endpoint with new images"),
    ]
    for step, detail in workflow_steps:
        print(f"  {step:<20} → {detail}")


# ──────────────────────────────────────────────────────────────
# 3. Video Analysis Services Overview
# ──────────────────────────────────────────────────────────────
def demo_video_services():
    """
    AI-102: Know when to use Video Indexer vs Spatial Analysis

    Video Indexer: Rich insights from recorded/live video
    - Transcripts, topics, face detection, brand mentions
    - Use case: Media archives, meeting recordings, content search

    Spatial Analysis: Real-time people presence/movement detection
    - Count people, detect zone entry/exit, crowd density
    - Runs as CONTAINER (edge/local)
    - Does NOT identify people — anonymous detection only
    - Use case: Retail analytics, safety monitoring, queue management
    """
    print("\n--- Video Analysis Services ---")

    print("\n  AZURE AI VIDEO INDEXER")
    print("  Simulated insights from 'company_meeting.mp4':")
    simulated_video_insights = {
        "duration": "00:45:23",
        "transcript": "We discussed Q3 results which showed 23% growth...",
        "topics": ["Q3 Financial Results", "Product Roadmap", "Market Expansion"],
        "keywords": ["revenue", "growth", "Azure", "AI strategy"],
        "speakers": ["Speaker_1", "Speaker_2", "Speaker_3"],
        "brands": ["Microsoft", "Azure", "Contoso"],
        "faces_detected": 3
    }
    for key, value in simulated_video_insights.items():
        print(f"    {key}: {value}")

    print("\n  SPATIAL ANALYSIS (container-based)")
    print("  Simulated real-time events from IP camera feed:")
    spatial_events = [
        {"timestamp": "10:32:15", "event": "PersonEntersZone",
         "zone": "entrance", "person_count_in_zone": 1},
        {"timestamp": "10:32:45", "event": "PersonEntersZone",
         "zone": "entrance", "person_count_in_zone": 2},
        {"timestamp": "10:35:00", "event": "ZoneCrowdThresholdExceeded",
         "zone": "checkout", "count": 12, "threshold": 10},
        {"timestamp": "10:38:22", "event": "PersonExitsZone",
         "zone": "entrance", "person_count_in_zone": 1},
    ]
    for event in spatial_events:
        print(f"    [{event['timestamp']}] {event['event']} — "
              f"Zone: {event.get('zone', 'N/A')}, "
              f"Count: {event.get('person_count_in_zone') or event.get('count', 'N/A')}")

    print("\n  [EXAM KEY DIFFERENCES]")
    print("  Video Indexer → cloud-based, recorded/live, rich insights, supports face ID")
    print("  Spatial Analysis → edge container, live only, people tracking (anonymous)")
    print("  [EXAM RULE] 'Count people in store / detect social distancing' → Spatial Analysis")
    print("  [EXAM RULE] 'Extract transcript/topics from meeting recording' → Video Indexer")


# ──────────────────────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=== AI-102 Domain 4: Computer Vision Demo ===")

    if SIMULATION_MODE:
        print("\n[INFO] Running in SIMULATION MODE (no Azure credentials found)")
        print("[INFO] Set VISION_ENDPOINT to run with real Azure resources\n")

    demo_image_analysis()
    demo_custom_vision_concepts()
    demo_video_services()

    print("\n✅ Domain 4 demo complete!")
    print("\nKey AI-102 exam reminders:")
    print("  - OCR handles printed AND handwritten text in one Read API call")
    print("  - Custom Vision classification = WHAT; object detection = WHERE")
    print("  - High precision + low recall = model misses many defects")
    print("  - Spatial Analysis runs as a CONTAINER — processes locally")
    print("  - Video Indexer = cloud service for rich video insights")
    print("  - Azure AI Face (identity) requires ADDITIONAL ACCESS APPROVAL")
