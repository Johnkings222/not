#!/usr/bin/env python3
"""
Test the fall detection system on our dataset
"""

from fall_detection_mediapipe import FallDetector
import os

def main():
    detector = FallDetector()

    print("Testing Fall Detection on Dataset...")

    # Test on training images
    train_folder = "fall_dataset/images/train"
    if os.path.exists(train_folder):
        print(f"Processing images from: {train_folder}")
        results = detector.test_on_dataset(train_folder)

        # Print detailed results
        print("\n" + "="*50)
        print("FALL DETECTION RESULTS")
        print("="*50)

        total = len(results)
        falls_detected = sum(1 for r in results if r['fall_detected'])

        print(f"Total images processed: {total}")
        print(f"Falls detected: {falls_detected}")
        print(f"Normal activities: {total - falls_detected}")
        print(f"Fall detection rate: {falls_detected/total*100:.1f}%")

        print("\nDetailed Results:")
        for result in results:
            status = "FALL" if result['fall_detected'] else "NORMAL"
            print(f"  {result['image']}: {status}")

    else:
        print(f"Error: Dataset folder '{train_folder}' not found!")

if __name__ == "__main__":
    main()