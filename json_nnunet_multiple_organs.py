import json
from pathlib import Path
import os

# root = Path("/home/jovyan/work/nnUNet/nnUNet_raw/Dataset001_TorsoHeartSeg")
# img_tr = root / "imagesTr"
# lab_tr = root / "labelsTr"

# # Extract base IDs from image filenames (remove trailing "_0000")
# image_files = sorted(img_tr.glob("*_0000.nii.gz"))
# common_ids = []
# ids_to_skip = ['TorsoHeartSeg64_0194', 'TorsoHeartSeg64_0240', 'TorsoHeartSeg64_0311']

# # Step 1: Remove files if they exist
# for bad_case_id in ids_to_skip:
#     image_file = img_tr / f"{bad_case_id}_0000.nii.gz"
#     label_file = lab_tr / f"{bad_case_id}.nii.gz"
    
#     for f in [image_file, label_file]:
#         if f.exists():
#             f.unlink()
#             print(f"🗑️ Removed: {f.name}")
#         else:
#             print(f"✅ Already missing: {f.name}")

# for img_path in image_files:
#     img_stem = img_path.stem              # e.g., "TorsoHeartSeg64_0000_0000"
#     case_id = "_".join(img_stem.split("_")[:-1])  # "TorsoHeartSeg64_0000"
#     label_path = lab_tr / f"{case_id}.nii.gz"
#     # print(case_id)

#     if label_path.exists():
#         if case_id in ids_to_skip:
#             print(f"⚠️  Skipping {case_id}: label not found")
#             pass
#         else:
#             common_ids.append(case_id)
# print(len(common_ids))
# if not common_ids:
#     raise ValueError("❌ No matching image-label pairs found!")

# Build dataset dict
# dataset = {
#     "labels": {
#     "background": 0,
#     "heart": 1,
#     "spinal_cord": 2,
#     "vertebrae_C1": 3,
#     "vertebrae_C2": 4,
#     "vertebrae_C3": 5,
#     "vertebrae_C4": 6,
#     "vertebrae_C5": 7,
#     "vertebrae_C6": 8,
#     "vertebrae_C7": 9,
#     "vertebrae_T1": 10,
#     "vertebrae_T2": 11,
#     "vertebrae_T3": 12,
#     "vertebrae_T4": 13,
#     "vertebrae_T5": 14,
#     "vertebrae_T6": 15,
#     "vertebrae_T7": 16,
#     "vertebrae_T8": 17,
#     "vertebrae_T9": 18,
#     "vertebrae_T10": 19,
#     "vertebrae_T11": 20,
#     "vertebrae_T12": 21,
#     "vertebrae_L1": 22,
#     "vertebrae_L2": 23,
#     "vertebrae_L3": 24,
#     "vertebrae_L4": 25,
#     "vertebrae_L5": 26,
#     "vertebrae_S1": 27
        
#     },
#     "channel_names": {
#         "0": "torso_mask"
#     },
#     "numTraining": 459,
#     "numTest": 29,
#     "file_ending": ".nii.gz"
# }
target_base = "/home/sarvagya-pc/Desktop/nnUNet_old/nnUNet_raw/Dataset504_GMSpine"
num_training_cases = len(os.listdir(os.path.join(target_base, "labelsTr")))
# dataset = {
#     "labels": {
#     "background": 0,
#     "spinal_cord": 1,
        
#     },
#     "channel_names": {
#         "0": "torso_mask"
#     },
#     "numTraining": 95,
#     "file_ending": ".nii"
# }

json_dict = {
    "name": "GMSpinePredictor",
    "description": "Predict Spinal Cord from Organ Masks",
    "reference": "My Project",
    "licence": "CC-BY-SA 4.0",
    "release": "1.0",
    "tensorImageSize": "3D", 
    "modality": {
        "0": "MRI"  # We use 'MRI' generic tag because 'CT' implies Hounsfield units
    },
    # THIS IS THE MOST IMPORTANT PART:
    "channel_names": {
        "0": "AnatomyMap"
},
    "labels": {
        "background": 0,
        "whole_spine": [1, 2],
        "gray_matter": [2]
    },
    "regions_class_order": [1, 2],

    "numTraining": num_training_cases,
    "file_ending": ".nii.gz"
}

# Save to dataset.json
with open("/home/sarvagya-pc/Desktop/nnUNet_old/nnUNet_raw/Dataset504_GMSpine/dataset.json", "w") as f:
    json.dump(json_dict, f, indent=4)

print(f"✅ dataset.json written with {num_training_cases} training pairs.")

# # Setup
# dataset_id = "Dataset509_TorsoHeartSeg64"
# bad_case_id = "TorsoHeartSeg64_0194"
# root = Path(f"/home/jovyan/work/nnUNet/nnUNet_raw/{dataset_id}")
# imagesTr = root / "imagesTr"
# labelsTr = root / "labelsTr"

# # Step 1: Remove files if they exist
# image_file = imagesTr / f"{bad_case_id}_0000.nii.gz"
# label_file = labelsTr / f"{bad_case_id}.nii.gz"

# for f in [image_file, label_file]:
#     if f.exists():
#         f.unlink()
#         print(f"🗑️ Removed: {f.name}")
#     else:
#         print(f"✅ Already missing: {f.name}")

# # Step 2: Rebuild valid case list
# valid_ids = sorted([
#     f.stem.replace("_0000", "")
#     for f in imagesTr.glob("*_0000.nii.gz")
#     if (labelsTr / f"{f.stem.replace('_0000','')}.nii.gz").exists()
# ])

# print(f"🧼 Final case count: {len(valid_ids)}")

# # Step 3: Rebuild dataset.json
# dataset = {
#     "channel_names": {
#         "0": "torso_mask"
#     },
#     "labels": {
#         "background": 0,
#         "heart": 1
#     },
#     "numTraining": len(valid_ids),
#     "file_ending": ".nii.gz"
# }

# # Save
# with open(root / "dataset.json", "w") as f:
#     json.dump(dataset, f, indent=2)

# print("✅ Updated dataset.json written.")